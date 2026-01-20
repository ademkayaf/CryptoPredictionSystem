"""Redis client for caching."""

import json
from typing import Optional, Any
import redis
from redis.exceptions import RedisError

from app.config import settings, get_redis_url
from app.core.logging_config import get_logger
from app.core.exceptions import CacheException

logger = get_logger(__name__)


class RedisClient:
    """Redis client wrapper for caching operations."""

    def __init__(self):
        """Initialize Redis client."""
        try:
            self.client = redis.from_url(
                get_redis_url(),
                decode_responses=True,
                socket_connect_timeout=5
            )
            # Test connection
            self.client.ping()
            logger.info("Redis connection established")
        except RedisError as e:
            logger.error(f"Failed to connect to Redis: {e}")
            self.client = None

    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache.
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None
        """
        if not self.client:
            return None
        
        try:
            value = self.client.get(key)
            if value:
                return json.loads(value)
            return None
        except (RedisError, json.JSONDecodeError) as e:
            logger.warning(f"Error getting cache key {key}: {e}")
            return None

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """
        Set value in cache.
        
        Args:
            key: Cache key
            value: Value to cache
            ttl: Time to live in seconds
            
        Returns:
            True if successful
        """
        if not self.client:
            return False
        
        try:
            json_value = json.dumps(value)
            if ttl:
                return self.client.setex(key, ttl, json_value)
            else:
                return self.client.set(key, json_value)
        except (RedisError, TypeError) as e:
            logger.warning(f"Error setting cache key {key}: {e}")
            return False

    def delete(self, key: str) -> bool:
        """
        Delete key from cache.
        
        Args:
            key: Cache key
            
        Returns:
            True if successful
        """
        if not self.client:
            return False
        
        try:
            return bool(self.client.delete(key))
        except RedisError as e:
            logger.warning(f"Error deleting cache key {key}: {e}")
            return False

    def exists(self, key: str) -> bool:
        """
        Check if key exists in cache.
        
        Args:
            key: Cache key
            
        Returns:
            True if key exists
        """
        if not self.client:
            return False
        
        try:
            return bool(self.client.exists(key))
        except RedisError as e:
            logger.warning(f"Error checking cache key {key}: {e}")
            return False

    def clear_pattern(self, pattern: str) -> int:
        """
        Clear all keys matching pattern.
        
        Args:
            pattern: Redis key pattern (e.g., "model:*")
            
        Returns:
            Number of keys deleted
        """
        if not self.client:
            return 0
        
        try:
            keys = self.client.keys(pattern)
            if keys:
                return self.client.delete(*keys)
            return 0
        except RedisError as e:
            logger.warning(f"Error clearing cache pattern {pattern}: {e}")
            return 0


# Global Redis client instance
redis_client = RedisClient()
