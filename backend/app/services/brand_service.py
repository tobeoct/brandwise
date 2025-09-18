from typing import Dict, Any
from sqlalchemy.orm import Session
import logging
import sys
import os

from app.models.company import Company
from app.models.brand import BrandProfile

# Import with proper path handling for both local and Docker environments
try:
    from clients.openai_client import openai_client
    from prompts.prompt_manager import prompt_manager
except ImportError:
    # Add the backend directory to the path for Docker environment
    backend_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.path.append(backend_dir)
    from clients.openai_client import openai_client
    from prompts.prompt_manager import prompt_manager

logger = logging.getLogger(__name__)


class BrandService:
    def __init__(self, db: Session):
        self.db = db

    async def create_brand_profile(self, company_id: int, brand_data: Dict[str, Any], user_id: int) -> Dict[str, Any]:
        """Create brand profile and OpenAI assistant"""
        try:
            # Verify company ownership
            company = self.db.query(Company).filter(
                Company.id == company_id,
                Company.owner_id == user_id
            ).first()

            if not company:
                raise Exception("Company not found or access denied")

            # Check if brand profile already exists
            existing_profile = self.db.query(BrandProfile).filter(
                BrandProfile.company_id == company_id
            ).first()

            if existing_profile:
                raise Exception("Brand profile already exists for this company")

            # Prepare brand profile data for AI assistant
            assistant_data = {
                "company_name": company.name,
                "industry": company.industry,
                "brand_voice": brand_data["brand_voice"],
                "target_audience": brand_data["target_audience"],
                "core_messages": brand_data["core_messages"],
                "communication_guidelines": brand_data["communication_guidelines"],
                "content_goals": brand_data["content_goals"]
            }

            # Create OpenAI Assistant
            assistant_id = await openai_client.create_assistant(assistant_data)

            # Generate system prompt
            system_prompt = self._generate_system_prompt(assistant_data)

            # Create brand profile in database
            brand_profile = BrandProfile(
                company_id=company_id,
                target_audience=brand_data["target_audience"],
                brand_voice=brand_data["brand_voice"],
                core_messages=brand_data["core_messages"],
                communication_guidelines=brand_data["communication_guidelines"],
                content_goals=brand_data["content_goals"],
                assistant_id=assistant_id,
                system_prompt=system_prompt
            )

            self.db.add(brand_profile)
            self.db.commit()
            self.db.refresh(brand_profile)

            logger.info(f"Created brand profile for company {company_id} with assistant {assistant_id}")

            return {
                "brand_profile_id": brand_profile.id,
                "assistant_id": assistant_id,
                "status": "created"
            }

        except Exception as e:
            logger.error(f"Failed to create brand profile: {e}")
            raise

    def get_brand_profile(self, company_id: int, user_id: int) -> Dict[str, Any]:
        """Get brand profile for a company"""
        try:
            # Verify company ownership and get brand profile
            brand_profile = (
                self.db.query(BrandProfile)
                .join(Company)
                .filter(
                    BrandProfile.company_id == company_id,
                    Company.owner_id == user_id
                )
                .first()
            )

            if not brand_profile:
                raise Exception("Brand profile not found or access denied")

            return {
                "id": brand_profile.id,
                "company_id": brand_profile.company_id,
                "target_audience": brand_profile.target_audience,
                "brand_voice": brand_profile.brand_voice,
                "core_messages": brand_profile.core_messages,
                "communication_guidelines": brand_profile.communication_guidelines,
                "content_goals": brand_profile.content_goals,
                "assistant_id": brand_profile.assistant_id,
                "created_at": brand_profile.created_at.isoformat()
            }

        except Exception as e:
            logger.error(f"Failed to get brand profile: {e}")
            raise

    async def update_brand_profile(self, company_id: int, brand_data: Dict[str, Any], user_id: int) -> Dict[str, Any]:
        """Update brand profile and recreate AI assistant if needed"""
        try:
            # Get existing brand profile
            brand_profile = (
                self.db.query(BrandProfile)
                .join(Company)
                .filter(
                    BrandProfile.company_id == company_id,
                    Company.owner_id == user_id
                )
                .first()
            )

            if not brand_profile:
                raise Exception("Brand profile not found or access denied")

            # Update brand profile fields
            brand_profile.target_audience = brand_data.get("target_audience", brand_profile.target_audience)
            brand_profile.brand_voice = brand_data.get("brand_voice", brand_profile.brand_voice)
            brand_profile.core_messages = brand_data.get("core_messages", brand_profile.core_messages)
            brand_profile.communication_guidelines = brand_data.get("communication_guidelines", brand_profile.communication_guidelines)
            brand_profile.content_goals = brand_data.get("content_goals", brand_profile.content_goals)

            # Check if significant changes require new assistant
            significant_changes = any([
                "brand_voice" in brand_data,
                "core_messages" in brand_data,
                "communication_guidelines" in brand_data
            ])

            if significant_changes:
                # Create new assistant with updated brand data
                company = self.db.query(Company).filter(Company.id == company_id).first()
                assistant_data = {
                    "company_name": company.name,
                    "industry": company.industry,
                    "brand_voice": brand_profile.brand_voice,
                    "target_audience": brand_profile.target_audience,
                    "core_messages": brand_profile.core_messages,
                    "communication_guidelines": brand_profile.communication_guidelines,
                    "content_goals": brand_profile.content_goals
                }

                new_assistant_id = await openai_client.create_assistant(assistant_data)
                brand_profile.assistant_id = new_assistant_id
                brand_profile.system_prompt = self._generate_system_prompt(assistant_data)

            self.db.commit()

            return {
                "brand_profile_id": brand_profile.id,
                "assistant_id": brand_profile.assistant_id,
                "status": "updated",
                "assistant_recreated": significant_changes
            }

        except Exception as e:
            logger.error(f"Failed to update brand profile: {e}")
            raise

    def _generate_system_prompt(self, brand_data: Dict[str, Any]) -> str:
        """Generate comprehensive system prompt from brand data using templates"""
        try:
            return prompt_manager.render_template("brand_assistant", **brand_data)
        except Exception as e:
            logger.error(f"Failed to render brand assistant template: {e}")
            # Fallback to basic prompt if template fails
            return f"You are a brand assistant for {brand_data.get('company_name', 'the company')} with {brand_data.get('brand_voice', 'professional')} voice targeting {brand_data.get('target_audience', 'general audience')}."