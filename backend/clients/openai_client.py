import json
import logging
from typing import Dict, Any, Optional
from openai import OpenAI
from app.core.config import settings
from prompts.prompt_manager import prompt_manager

logger = logging.getLogger(__name__)


class OpenAIClient:
    def __init__(self):
        logger.info("Initializing OpenAI Client")
        logger.debug(f"Using OpenAI API Key: {settings.OPENAI_API_KEY[:5]}***")
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    async def create_assistant(self, brand_profile: Dict[str, Any]) -> str:
        """Create OpenAI Assistant with brand-specific system prompt"""
        try:
            system_prompt = self._build_brand_system_prompt(brand_profile)

            assistant = self.client.beta.assistants.create(
                name=f"Brand Assistant - {brand_profile['company_name']}",
                instructions=system_prompt,
                model="gpt-4-1106-preview",
                tools=[{"type": "code_interpreter"}]
            )

            logger.info(f"Created assistant {assistant.id} for company {brand_profile['company_name']}")
            return assistant.id

        except Exception as e:
            logger.error(f"Failed to create OpenAI assistant: {e}")
            raise

    async def analyze_content_goal(self, goal_data: Dict[str, Any]) -> Dict[str, Any]:
        """Phase 1: Analyze content goal and recommend optimal styles"""
        try:
            system_prompt = prompt_manager.get_system_prompt("style_analysis")
            user_prompt = prompt_manager.render_prompt("style_analysis", goal_data)

            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )

            content = response.choices[0].message.content
            return json.loads(content)

        except Exception as e:
            logger.error(f"Failed to analyze content goal: {e}")
            raise

    async def generate_platform_content(self, platform: str, content_data: Dict[str, Any]) -> Dict[str, Any]:
        """Phase 2: Generate platform-optimized content"""
        try:
            template_name = f"{platform}_optimization"
            system_prompt = prompt_manager.get_system_prompt(template_name)
            user_prompt = prompt_manager.render_prompt(template_name, content_data)

            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )

            content = response.choices[0].message.content
            return json.loads(content)

        except Exception as e:
            logger.error(f"Failed to generate {platform} content: {e}")
            raise

    async def refine_content(self, content: str, feedback: str, brand_context: Dict[str, Any]) -> str:
        """Refine content based on user feedback using templates"""
        try:
            system_prompt = prompt_manager.get_system_prompt("content_refinement")
            user_prompt = prompt_manager.render_prompt("content_refinement", {
                "original_content": content,
                "feedback": feedback,
                "brand_voice": brand_context.get('brand_voice', ''),
                "core_messages": brand_context.get('core_messages', [])
            })

            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:
            logger.error(f"Failed to refine content: {e}")
            raise

    async def generate_ai_insights(self, campaign_data: Dict[str, Any]) -> str:
        """Generate AI insights for campaign analytics using templates"""
        try:
            system_prompt = prompt_manager.get_system_prompt("analytics_insights")
            user_prompt = prompt_manager.render_prompt("analytics_insights", campaign_data)

            response = self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:
            logger.error(f"Failed to generate AI insights: {e}")
            raise

    def _build_brand_system_prompt(self, brand_profile: Dict[str, Any]) -> str:
        """Build comprehensive system prompt from brand profile using templates"""
        try:
            return prompt_manager.render_template("brand_assistant", **brand_profile)
        except Exception as e:
            logger.error(f"Failed to render brand assistant template: {e}")
            # Fallback to basic prompt if template fails
            return f"You are a brand assistant for {brand_profile.get('company_name', 'the company')}."


# Global instance - lazy loaded
_openai_client = None

def get_openai_client():
    global _openai_client
    if _openai_client is None:
        _openai_client = OpenAIClient()
    return _openai_client

# Create a proxy object that defers initialization
class OpenAIClientProxy:
    def __getattr__(self, name):
        client = get_openai_client()
        return getattr(client, name)

openai_client = OpenAIClientProxy()