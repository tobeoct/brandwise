from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class SocialPlatform(ABC):
    """Abstract base class for social media platform integrations"""

    def __init__(self, platform_name: str):
        self.platform_name = platform_name

    @abstractmethod
    async def authenticate(self, auth_data: Dict[str, Any]) -> Dict[str, Any]:
        """Authenticate with the platform using OAuth"""
        pass

    @abstractmethod
    async def post_content(self, content: str, access_token: str, **kwargs) -> Dict[str, Any]:
        """Post content to the platform"""
        pass

    @abstractmethod
    async def get_post_metrics(self, post_id: str, access_token: str) -> Dict[str, Any]:
        """Get metrics for a specific post"""
        pass

    @abstractmethod
    async def validate_token(self, access_token: str) -> bool:
        """Validate if access token is still valid"""
        pass

    def format_error_response(self, error: Exception) -> Dict[str, Any]:
        """Format error response consistently across platforms"""
        return {
            "success": False,
            "error": str(error),
            "platform": self.platform_name
        }

    def format_success_response(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Format success response consistently across platforms"""
        return {
            "success": True,
            "data": data,
            "platform": self.platform_name
        }