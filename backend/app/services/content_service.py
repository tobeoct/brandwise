from typing import Dict, Any, List
from sqlalchemy.orm import Session
import logging
import json
import sys
import os

# Add the backend directory to the path so we can import from clients
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models.company import Company
from app.models.brand import BrandProfile
from app.models.content import Content
from clients.openai_client import openai_client
from prompts.prompt_manager import prompt_manager

logger = logging.getLogger(__name__)


class ContentService:
    def __init__(self, db: Session):
        self.db = db

    async def analyze_content_goal(self, company_id: int, goal_request: Dict[str, Any], user_id: int) -> Dict[str, Any]:
        """Phase 1: AI analyzes content goal and recommends 3 optimal styles"""
        try:
            # Verify company ownership
            company = self.db.query(Company).filter(
                Company.id == company_id,
                Company.owner_id == user_id
            ).first()

            if not company:
                raise Exception("Company not found or access denied")

            # Get brand profile
            brand_profile = self.db.query(BrandProfile).filter(
                BrandProfile.company_id == company_id
            ).first()

            if not brand_profile:
                raise Exception("Brand profile not found. Complete onboarding first.")

            # Prepare data for AI analysis
            analysis_data = {
                "content_goal": goal_request["content_goal"],
                "target_platform": goal_request.get("target_platform", "general"),
                "target_audience": brand_profile.target_audience,
                "industry": company.industry,
                "brand_voice": brand_profile.brand_voice
            }

            # Call OpenAI for style analysis
            style_recommendations = await openai_client.analyze_content_goal(analysis_data)

            # Store the analysis for later content generation
            content_record = Content(
                company_id=company_id,
                content_brief=goal_request["content_brief"],
                content_goal=goal_request["content_goal"],
                document_context=goal_request.get("document_context"),
                recommended_styles=style_recommendations,
                status="style_analyzed"
            )

            self.db.add(content_record)
            self.db.commit()
            self.db.refresh(content_record)

            return {
                "content_id": content_record.id,
                "recommended_styles": style_recommendations,
                "status": "ready_for_generation"
            }

        except Exception as e:
            logger.error(f"Content goal analysis failed: {e}")
            raise

    async def generate_platform_content(self, company_id: int, generation_request: Dict[str, Any], user_id: int) -> Dict[str, Any]:
        """Phase 2: Generate platform-optimized content using AI-recommended styles"""
        try:
            # Verify company ownership
            company = self.db.query(Company).filter(
                Company.id == company_id,
                Company.owner_id == user_id
            ).first()

            if not company:
                raise Exception("Company not found or access denied")

            # Get content record
            content_id = generation_request["content_id"]
            content_record = self.db.query(Content).filter(
                Content.id == content_id,
                Content.company_id == company_id
            ).first()

            if not content_record:
                raise Exception("Content record not found")

            # Get brand profile
            brand_profile = self.db.query(BrandProfile).filter(
                BrandProfile.company_id == company_id
            ).first()

            # Get selected style from recommendations
            selected_style_index = generation_request["selected_style_index"]
            recommended_styles = content_record.recommended_styles["recommended_styles"]
            selected_style = recommended_styles[selected_style_index]

            # Generate content for each requested platform
            target_platforms = generation_request["target_platforms"]
            generated_content = {}

            for platform in target_platforms:
                # Prepare data for platform-specific generation
                generation_data = {
                    "content": content_record.content_brief,
                    "selected_style": selected_style["style_name"],
                    "content_goal": content_record.content_goal,
                    "brand_voice": brand_profile.brand_voice,
                    "target_audience": brand_profile.target_audience,
                    "industry": company.industry
                }

                # Add platform-specific data
                if platform == "linkedin":
                    generation_data["industry"] = company.industry
                elif platform == "facebook":
                    generation_data["target_audience"] = brand_profile.target_audience

                # Generate platform-optimized content
                platform_content = await openai_client.generate_platform_content(platform, generation_data)
                generated_content[platform] = {
                    "content": platform_content,
                    "style_used": selected_style,
                    "generated_at": content_record.created_at.isoformat()
                }

            # Update content record with generated content
            content_record.generated_content = generated_content
            content_record.status = "generated"

            self.db.commit()

            return {
                "content_id": content_record.id,
                "generated_content": generated_content,
                "status": "ready_for_review"
            }

        except Exception as e:
            logger.error(f"Content generation failed: {e}")
            raise

    async def refine_content(self, content_id: int, refinement_request: Dict[str, Any], user_id: int) -> Dict[str, Any]:
        """Refine generated content based on user feedback"""
        try:
            # Get content record with company verification
            content_record = self.db.query(Content).join(Company).filter(
                Content.id == content_id,
                Company.owner_id == user_id
            ).first()

            if not content_record:
                raise Exception("Content not found or access denied")

            # Get brand context
            brand_profile = self.db.query(BrandProfile).filter(
                BrandProfile.company_id == content_record.company_id
            ).first()

            brand_context = {
                "brand_voice": brand_profile.brand_voice,
                "core_messages": brand_profile.core_messages
            }

            platform = refinement_request["platform"]
            feedback = refinement_request["feedback"]
            current_content = content_record.generated_content[platform]["content"]["optimized_content"]

            # Refine content using AI
            refined_content = await openai_client.refine_content(current_content, feedback, brand_context)

            # Update the generated content
            updated_content = content_record.generated_content.copy()
            updated_content[platform]["content"]["optimized_content"] = refined_content
            updated_content[platform]["refined"] = True
            updated_content[platform]["refinement_feedback"] = feedback

            content_record.generated_content = updated_content
            self.db.commit()

            return {
                "content_id": content_record.id,
                "platform": platform,
                "refined_content": refined_content,
                "status": "refined"
            }

        except Exception as e:
            logger.error(f"Content refinement failed: {e}")
            raise

    def get_content_history(self, company_id: int, user_id: int) -> List[Dict[str, Any]]:
        """Get content generation history for a company"""
        try:
            # Verify company ownership
            company = self.db.query(Company).filter(
                Company.id == company_id,
                Company.owner_id == user_id
            ).first()

            if not company:
                raise Exception("Company not found or access denied")

            # Get content records
            content_records = self.db.query(Content).filter(
                Content.company_id == company_id
            ).order_by(Content.created_at.desc()).all()

            return [
                {
                    "id": record.id,
                    "content_brief": record.content_brief,
                    "content_goal": record.content_goal,
                    "status": record.status,
                    "recommended_styles": record.recommended_styles,
                    "generated_content": record.generated_content,
                    "created_at": record.created_at.isoformat()
                }
                for record in content_records
            ]

        except Exception as e:
            logger.error(f"Failed to get content history: {e}")
            raise