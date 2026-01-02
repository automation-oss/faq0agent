"""
Simple in-memory cache for web scraping results.
"""
import time
from typing import Optional, Dict, Any
from config import config

class SimpleCache:
    """Simple in-memory cache with expiration"""
    
    def __init__(self, expiry_seconds: int = None):
        """
        Initialize cache.
        
        Args:
            expiry_seconds: Cache expiration time in seconds
        """
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.expiry_seconds = expiry_seconds or config.CACHE_EXPIRY_SECONDS
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache.
        
        Args:
            key: Cache key
            
        Returns:
            Cached value if exists and not expired, None otherwise
        """
        if key not in self.cache:
            return None
        
        entry = self.cache[key]
        if time.time() - entry['timestamp'] > self.expiry_seconds:
            # Expired, remove from cache
            del self.cache[key]
            return None
        
        return entry['value']
    
    def set(self, key: str, value: Any) -> None:
        """
        Set value in cache.
        
        Args:
            key: Cache key
            value: Value to cache
        """
        self.cache[key] = {
            'value': value,
            'timestamp': time.time()
        }
    
    def clear(self) -> None:
        """Clear all cache entries"""
        self.cache.clear()
    
    def remove(self, key: str) -> None:
        """
        Remove specific key from cache.
        
        Args:
            key: Cache key to remove
        """
        if key in self.cache:
            del self.cache[key]

# Global cache instance
scrape_cache = SimpleCache()
