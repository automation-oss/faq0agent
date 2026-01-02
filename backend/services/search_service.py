"""
Search service that coordinates web scraping.
Searches BillingParadise.com exclusively for comprehensive content synthesis.
Implements Google AI Overview style results with only BillingParadise sources.
"""
from typing import Dict, Optional, Any
from services.web_scraper import web_scraper
from services.online_search_service import online_search
from utils.logger import logger


class SearchService:
    """Service for searching and scraping BillingParadise.com exclusively for Google AI Overview style results"""
    
    def __init__(self):
        self.scraper = web_scraper
        self.online_search = online_search
    
    def search(self, query: str, use_fallback: bool = False) -> Dict[str, Any]:
        """
        Search BillingParadise.com for relevant content.
        Returns comprehensive results from BillingParadise only - like Google AI Overview.
        
        Args:
            query: User's search query
            use_fallback: Whether to use online search as fallback (default: False - only BillingParadise)
            
        Returns:
            Dictionary containing search results with primaryUrl, additionalUrls, content, and source
        """
        logger.info(f"Searching BillingParadise for: {query}")
        
        try:
            # Search BillingParadise for comprehensive content
            results = self.scraper.search_site(query)
            
            # Check if we got good results from BillingParadise
            if results.get('content') and len(results.get('content')) > 100:
                logger.info(f"Found results on BillingParadise. Primary URL: {results.get('primaryUrl')}")
                results['source'] = 'billingparadise'
                return results
            
            # If no results or poor results, fall back to online search
            logger.info("BillingParadise search yielded limited results. Falling back to online search.")
            online_results = self.online_search.search_online(query)
            
            if online_results:
                logger.info(f"Found online results. Primary URL: {online_results.get('primaryUrl')}")
                online_results['source'] = 'external'
                return online_results
            
            # If both fail, return empty results
            return {
                'primaryUrl': None,
                'additionalUrls': [],
                'content': '',
                'source': 'error'
            }
            
        except Exception as e:
            logger.error(f"Search failed: {str(e)}")
            
            # Try online search as last resort if scraper failed completely
            try:
                logger.info("Scraper failed, attempting online search...")
                online_results = self.online_search.search_online(query)
                if online_results:
                    online_results['source'] = 'external'
                    return online_results
            except Exception as inner_e:
                logger.error(f"Online search fallback also failed: {str(inner_e)}")
            
            return {
                'primaryUrl': None,
                'additionalUrls': [],
                'content': '',
                'source': 'error'
            }


# Global search service instance
search_service = SearchService()
