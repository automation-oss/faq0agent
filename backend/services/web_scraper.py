"""
Web scraping service for BillingParadise.com
"""
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Any
from urllib.parse import urljoin, urlparse
import re

from config import config
from utils.logger import logger
from utils.cache import scrape_cache


class WebScraper:
    """Web scraper for BillingParadise.com"""
    
    def __init__(self):
        self.base_url = config.BILLINGPARADISE_BASE_URL
        self.timeout = config.REQUEST_TIMEOUT
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def scrape_page(self, url: str) -> Optional[str]:
        """
        Scrape content from a specific URL.
        
        Args:
            url: URL to scrape
            
        Returns:
            Extracted text content or None if failed
        """
        # Check cache first
        cached_content = scrape_cache.get(url)
        if cached_content:
            logger.info(f"Cache hit for URL: {url}")
            return cached_content
        
        try:
            logger.info(f"Scraping URL: {url}")
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Extract text from main content areas
            main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=re.compile(r'content|main|article'))
            
            if main_content:
                text = main_content.get_text(separator=' ', strip=True)
            else:
                # Fallback to body content
                text = soup.get_text(separator=' ', strip=True)
            
            # Clean up whitespace
            text = re.sub(r'\s+', ' ', text).strip()
            
            # Limit length
            max_length = 2000
            if len(text) > max_length:
                text = text[:max_length] + "..."
            
            # Cache the result
            scrape_cache.set(url, text)
            
            logger.info(f"Successfully scraped {len(text)} characters from {url}")
            return text
            
        except Exception as e:
            logger.error(f"Error scraping {url}: {str(e)}")
            return None
    
    def search_site(self, query: str) -> Dict[str, Any]:
        """
        Search BillingParadise.com for relevant pages based on query.
        Scrapes multiple pages to provide comprehensive content like Google AI Overview.
        
        Args:
            query: Search query
            
        Returns:
            Dictionary with primaryUrl, additionalUrls, combined_content, and source
        """
        # Detect specialty or topic from query
        specialty_urls = self._detect_specialty_urls(query)
        
        if specialty_urls:
            # Scrape multiple URLs for comprehensive content
            primary_url = specialty_urls[0]
            additional_urls = specialty_urls[1:5]  # Up to 4 additional URLs
            
            # Scrape primary content
            primary_content = self.scrape_page(primary_url)
            
            # Scrape additional URLs for comprehensive overview
            additional_contents = []
            for url in additional_urls:
                content = self.scrape_page(url)
                if content:
                    additional_contents.append({
                        'url': url,
                        'content': content
                    })
            
            # Combine all content for comprehensive overview
            combined_content = self._combine_content(primary_content, additional_contents)
            
            return {
                'primaryUrl': primary_url,
                'additionalUrls': additional_urls,  # Only BillingParadise URLs
                'content': combined_content or primary_content or '',
                'source': 'billingparadise'
            }
        
        # Fallback to general pages
        return self._get_general_results(query)
    
    def _detect_specialty_urls(self, query: str) -> List[str]:
        """
        Detect medical specialties or topics and return relevant URLs.
        
        Args:
            query: User query
            
        Returns:
            List of relevant URLs
        """
        query_lower = query.lower()
        
        # Medical specialties mapping
        specialty_map = {
            'cardiology': f'{self.base_url}/cardiology-medical-billing/',
            'dermatology': f'{self.base_url}/dermatology-medical-billing/',
            'orthopedic': f'{self.base_url}/orthopedic-medical-billing/',
            'radiology': f'{self.base_url}/radiology-medical-billing/',
            'neurology': f'{self.base_url}/neurology-medical-billing/',
            'pediatric': f'{self.base_url}/pediatric-medical-billing/',
            'oncology': f'{self.base_url}/oncology-medical-billing/',
            'gastroenterology': f'{self.base_url}/gastroenterology-medical-billing/',
            'urology': f'{self.base_url}/urology-medical-billing/',
            'ophthalmology': f'{self.base_url}/ophthalmology-medical-billing/',
        }
        
        # Topic mapping - expanded with more keywords
        topic_map = {
            'rcm': [f'{self.base_url}/revenue-cycle-management/', f'{self.base_url}/services/'],
            'revenue cycle': [f'{self.base_url}/revenue-cycle-management/', f'{self.base_url}/services/'],
            'revenue': [f'{self.base_url}/revenue-cycle-management/', f'{self.base_url}/services/'],
            'medical coding': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
            'coding': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
            'icd-10': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
            'cpt codes': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
            'hcpcs': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
            'claims': [f'{self.base_url}/claims-management/', f'{self.base_url}/services/'],
            'claims processing': [f'{self.base_url}/claims-management/', f'{self.base_url}/services/'],
            'denial': [f'{self.base_url}/denial-management/', f'{self.base_url}/services/'],
            'denials': [f'{self.base_url}/denial-management/', f'{self.base_url}/services/'],
            'billing': [f'{self.base_url}/medical-billing-services/', f'{self.base_url}/services/'],
            'medical billing': [f'{self.base_url}/medical-billing-services/', f'{self.base_url}/services/'],
            'credentialing': [f'{self.base_url}/credentialing-services/', f'{self.base_url}/services/'],
            'ar': [f'{self.base_url}/accounts-receivable/', f'{self.base_url}/services/'],
            'accounts receivable': [f'{self.base_url}/accounts-receivable/', f'{self.base_url}/services/'],
            'charge entry': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'payment posting': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'edi': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'compliance': [f'{self.base_url}/services/', f'{self.base_url}/about/'],
            'audit': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'payer': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'reimbursement': [f'{self.base_url}/services/', f'{self.base_url}/revenue-cycle-management/'],
            'appeal': [f'{self.base_url}/denial-management/', f'{self.base_url}/services/'],
            'modifier': [f'{self.base_url}/medical-coding-services/', f'{self.base_url}/services/'],
        }
        
        urls = []
        
        # Check for specialties
        for specialty, url in specialty_map.items():
            if specialty in query_lower:
                urls.append(url)
        
        # Check for topics
        for topic, topic_urls in topic_map.items():
            if topic in query_lower:
                urls.extend(topic_urls)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_urls = []
        for url in urls:
            if url not in seen:
                seen.add(url)
                unique_urls.append(url)
        
        return unique_urls
    
    def _get_general_results(self, query: str) -> Dict[str, Any]:
        """
        Get general BillingParadise pages when no specific match found.
        
        Args:
            query: User query
            
        Returns:
            Dictionary with default URLs and content
        """
        primary_url = f'{self.base_url}/services/'
        additional_urls = [
            f'{self.base_url}/about/',
            f'{self.base_url}/contact/',
            f'{self.base_url}/blog/',
        ]
        
        content = self.scrape_page(primary_url)
        
        return {
            'primaryUrl': primary_url,
            'additionalUrls': additional_urls,
            'content': content or 'BillingParadise.com offers comprehensive medical billing and RCM services.',
            'source': 'billingparadise'
        }
    
    def _combine_content(self, primary_content: str, additional_contents: List[Dict]) -> str:
        """
        Combine content from multiple pages into a comprehensive overview.
        Similar to Google AI Overview format.
        
        Args:
            primary_content: Content from primary URL
            additional_contents: List of dicts with url and content
            
        Returns:
            Combined and formatted content
        """
        combined = primary_content if primary_content else ""
        
        # Add key excerpts from additional content
        if additional_contents:
            combined += "\n\n### Additional Information:\n"
            for item in additional_contents:
                if item.get('content'):
                    # Extract first 200 chars as excerpt
                    excerpt = item['content'][:200].strip()
                    if not excerpt.endswith('.'):
                        excerpt = excerpt.rsplit(' ', 1)[0] + '.'
                    combined += f"\n• {excerpt}"
        
        return combined


# Global scraper instance
web_scraper = WebScraper()
