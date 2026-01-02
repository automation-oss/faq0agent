"""
Online search service for general web searches using Google Custom Search or DuckDuckGo.
Falls back to online sources when BillingParadise doesn't have relevant content.
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Any
import os
from utils.logger import logger

class OnlineSearchService:
    """Service for searching online sources for general knowledge questions"""
    
    def __init__(self):
        # DuckDuckGo API endpoint (free, no API key needed)
        self.search_api = "https://api.duckduckgo.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.timeout = 10
        
    def search_online(self, query: str) -> Dict[str, Any]:
        """
        Search online for general knowledge using DuckDuckGo.
        
        Args:
            query: Search query
            
        Returns:
            Dictionary with search results including URLs and content
        """
        try:
            logger.info(f"Searching online for: {query}")
            
            # Use DuckDuckGo search (free, no API key required)
            search_results = self._search_duckduckgo(query)
            
            if search_results:
                return search_results
            
            # Fallback: try fetching from general healthcare knowledge sources
            return self._get_fallback_sources(query)
            
        except Exception as e:
            logger.error(f"Online search failed: {str(e)}")
            return {
                'primaryUrl': None,
                'additionalUrls': [],
                'content': '',
                'source': 'error'
            }
    
    def _search_duckduckgo(self, query: str) -> Dict[str, Any]:
        """
        Search using DuckDuckGo API.
        
        Args:
            query: Search query
            
        Returns:
            Dictionary with search results
        """
        try:
            # DuckDuckGo instant answer API
            params = {
                'q': query,
                'format': 'json',
                'no_redirect': 1,
                'no_html': 1
            }
            
            response = requests.get(
                self.search_api,
                params=params,
                headers=self.headers,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Check if we got an instant answer
            if data.get('AbstractText'):
                logger.info(f"Found instant answer from DuckDuckGo")
                return {
                    'primaryUrl': data.get('AbstractURL', f'https://duckduckgo.com/?q={query}'),
                    'additionalUrls': [],
                    'content': data.get('AbstractText', ''),
                    'source': 'duckduckgo'
                }
            
            # If no instant answer, the search was still successful but we'll use fallback
            logger.info(f"No instant answer found, using alternative sources")
            return None
            
        except Exception as e:
            logger.error(f"DuckDuckGo search error: {str(e)}")
            return None
    
    def _get_fallback_sources(self, query: str) -> Dict[str, Any]:
        """
        Get fallback sources for common healthcare topics.
        Uses reputable healthcare websites.
        
        Args:
            query: Search query
            
        Returns:
            Dictionary with sources
        """
        query_lower = query.lower()
        
        # Map common healthcare topics to reliable sources
        source_map = {
            'insurance': {
                'primaryUrl': 'https://www.healthinsurance.gov/',
                'additionalUrls': [
                    'https://www.medicareamerica.com/',
                    'https://www.thebalancemoney.com/health-insurance',
                    'https://www.kff.org/'
                ],
                'content': 'Health insurance information from official government and industry sources.'
            },
            'medicare': {
                'primaryUrl': 'https://www.medicare.gov/',
                'additionalUrls': [
                    'https://www.medicaid.gov/',
                    'https://www.ssa.gov/benefits/medicare/',
                    'https://www.aarp.org/health/medicare/'
                ],
                'content': 'Official Medicare information and resources.'
            },
            'medicaid': {
                'primaryUrl': 'https://www.medicaid.gov/',
                'additionalUrls': [
                    'https://www.healthcare.gov/',
                    'https://www.ssa.gov/',
                    'https://medicaid.ncsl.org/'
                ],
                'content': 'Official Medicaid information and state programs.'
            },
            'health': {
                'primaryUrl': 'https://www.healthline.com/',
                'additionalUrls': [
                    'https://www.webmd.com/',
                    'https://www.mayoclinic.org/',
                    'https://www.nhs.uk/'
                ],
                'content': 'Health and medical information from trusted sources.'
            },
            'payment': {
                'primaryUrl': 'https://www.aapc.com/blog/',
                'additionalUrls': [
                    'https://www.ahima.org/',
                    'https://www.mgma.com/',
                    'https://www.himss.org/'
                ],
                'content': 'Healthcare payment and reimbursement information.'
            },
            'provider': {
                'primaryUrl': 'https://www.cms.gov/',
                'additionalUrls': [
                    'https://www.npi.gov/',
                    'https://www.hl7.org/',
                    'https://www.ncbi.nlm.nih.gov/'
                ],
                'content': 'Healthcare provider and network information.'
            }
        }
        
        # Check for keyword matches
        for keyword, sources in source_map.items():
            if keyword in query_lower:
                logger.info(f"Using fallback sources for keyword: {keyword}")
                sources['source'] = 'fallback'
                return sources
        
        # Default fallback sources
        default_sources = {
            'primaryUrl': 'https://www.healthline.com/',
            'additionalUrls': [
                'https://www.webmd.com/',
                'https://www.mayoclinic.org/',
                'https://www.cms.gov/'
            ],
            'content': 'General healthcare information from reputable sources.',
            'source': 'default_fallback'
        }
        
        logger.info("Using default fallback sources")
        return default_sources
    
    def fetch_page_content(self, url: str) -> Optional[str]:
        """
        Fetch and extract text content from a URL.
        
        Args:
            url: URL to fetch
            
        Returns:
            Extracted text content or None if failed
        """
        try:
            logger.info(f"Fetching content from: {url}")
            
            response = requests.get(
                url,
                headers=self.headers,
                timeout=self.timeout,
                allow_redirects=True
            )
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(['script', 'style', 'nav', 'footer']):
                script.decompose()
            
            # Extract main content
            text = soup.get_text(separator=' ', strip=True)
            
            # Clean whitespace
            import re
            text = re.sub(r'\s+', ' ', text).strip()
            
            # Limit content
            if len(text) > 3000:
                text = text[:3000] + "..."
            
            logger.info(f"Successfully fetched {len(text)} characters from {url}")
            return text if text else None
            
        except Exception as e:
            logger.error(f"Error fetching content from {url}: {str(e)}")
            return None


# Global instance
online_search = OnlineSearchService()
