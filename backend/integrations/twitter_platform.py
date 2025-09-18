import tweepy
from typing import Dict, Any
import logging
from .base_platform import SocialPlatform
from app.core.config import settings

logger = logging.getLogger(__name__)


class TwitterPlatform(SocialPlatform):
    def __init__(self):
        super().__init__("twitter")
        self.api_key = settings.TWITTER_API_KEY
        self.api_secret = settings.TWITTER_API_SECRET
        self.bearer_token = settings.TWITTER_BEARER_TOKEN

    async def authenticate(self, auth_data: Dict[str, Any]) -> Dict[str, Any]:
        """Handle Twitter OAuth authentication"""
        try:
            # OAuth 1.0a flow for Twitter
            auth = tweepy.OAuth1UserHandler(
                self.api_key,
                self.api_secret,
                callback=auth_data.get('callback_url')
            )

            # Get authorization URL
            auth_url = auth.get_authorization_url()

            return self.format_success_response({
                "auth_url": auth_url,
                "oauth_token": auth.request_token["oauth_token"],
                "oauth_token_secret": auth.request_token["oauth_token_secret"]
            })

        except Exception as e:
            logger.error(f"Twitter auth error: {e}")
            return self.format_error_response(e)

    async def complete_authentication(self, oauth_token: str, oauth_verifier: str) -> Dict[str, Any]:
        """Complete Twitter OAuth flow"""
        try:
            auth = tweepy.OAuth1UserHandler(self.api_key, self.api_secret)
            auth.request_token = {
                "oauth_token": oauth_token,
                "oauth_token_secret": oauth_verifier
            }

            access_token, access_token_secret = auth.get_access_token(oauth_verifier)

            # Get user info
            api = tweepy.API(auth)
            user = api.verify_credentials()

            return self.format_success_response({
                "access_token": access_token,
                "access_token_secret": access_token_secret,
                "user_id": user.id_str,
                "username": user.screen_name,
                "display_name": user.name
            })

        except Exception as e:
            logger.error(f"Twitter auth completion error: {e}")
            return self.format_error_response(e)

    async def post_content(self, content: str, access_token: str, access_token_secret: str, **kwargs) -> Dict[str, Any]:
        """Post tweet to Twitter"""
        try:
            auth = tweepy.OAuth1UserHandler(
                self.api_key,
                self.api_secret,
                access_token,
                access_token_secret
            )

            api = tweepy.API(auth)

            # Handle thread posting if content is too long
            if len(content) > 280:
                return await self._post_thread(api, content, **kwargs)
            else:
                tweet = api.update_status(content)
                return self.format_success_response({
                    "post_id": tweet.id_str,
                    "url": f"https://twitter.com/user/status/{tweet.id_str}",
                    "created_at": tweet.created_at.isoformat()
                })

        except Exception as e:
            logger.error(f"Twitter posting error: {e}")
            return self.format_error_response(e)

    async def _post_thread(self, api, content: str, **kwargs) -> Dict[str, Any]:
        """Post a Twitter thread for long content"""
        try:
            # Split content into tweets (accounting for "1/n" format)
            max_length = 270  # Leave room for thread numbering
            chunks = []
            words = content.split()
            current_chunk = ""

            for word in words:
                if len(current_chunk + " " + word) <= max_length:
                    current_chunk += " " + word if current_chunk else word
                else:
                    chunks.append(current_chunk)
                    current_chunk = word

            if current_chunk:
                chunks.append(current_chunk)

            # Post thread
            thread_tweets = []
            previous_tweet_id = None

            for i, chunk in enumerate(chunks):
                tweet_text = f"{chunk} ({i+1}/{len(chunks)})"

                if previous_tweet_id:
                    tweet = api.update_status(tweet_text, in_reply_to_status_id=previous_tweet_id)
                else:
                    tweet = api.update_status(tweet_text)

                thread_tweets.append({
                    "post_id": tweet.id_str,
                    "url": f"https://twitter.com/user/status/{tweet.id_str}",
                    "part": i + 1
                })
                previous_tweet_id = tweet.id

            return self.format_success_response({
                "thread_tweets": thread_tweets,
                "main_post_id": thread_tweets[0]["post_id"] if thread_tweets else None
            })

        except Exception as e:
            logger.error(f"Twitter thread posting error: {e}")
            return self.format_error_response(e)

    async def get_post_metrics(self, post_id: str, access_token: str) -> Dict[str, Any]:
        """Get Twitter post metrics"""
        try:
            # Note: This requires Twitter API v2 with appropriate permissions
            client = tweepy.Client(bearer_token=self.bearer_token)

            tweet = client.get_tweet(
                post_id,
                tweet_fields=['public_metrics', 'created_at']
            )

            if tweet.data:
                metrics = tweet.data.public_metrics
                return self.format_success_response({
                    "likes": metrics.get('like_count', 0),
                    "retweets": metrics.get('retweet_count', 0),
                    "replies": metrics.get('reply_count', 0),
                    "impressions": metrics.get('impression_count', 0),
                    "engagement": metrics.get('like_count', 0) + metrics.get('retweet_count', 0) + metrics.get('reply_count', 0),
                    "created_at": tweet.data.created_at.isoformat() if tweet.data.created_at else None
                })
            else:
                return self.format_error_response(Exception("Tweet not found"))

        except Exception as e:
            logger.error(f"Twitter metrics error: {e}")
            return self.format_error_response(e)

    async def validate_token(self, access_token: str) -> bool:
        """Validate Twitter access token"""
        try:
            auth = tweepy.OAuth1UserHandler(self.api_key, self.api_secret)
            auth.access_token = access_token
            api = tweepy.API(auth)
            api.verify_credentials()
            return True
        except:
            return False