"""
Módulo de ferramentas de web scraping
"""

from .web_scraping_tools import (
    fetch_webpage,
    parse_html,
    scrape_url,
    extract_text_from_html,
    find_elements_by_class,
    # Versões para uso direto (sem decorator)
    scrape_url_direct,
    fetch_webpage_direct,
    parse_html_direct,
    extract_text_direct,
    find_elements_direct
)

from .product_scraper import extract_product_details
from .protected_scraper import ProtectedScraper, get_protected_scraper

__all__ = [
    'fetch_webpage',
    'parse_html',
    'scrape_url',
    'extract_text_from_html',
    'find_elements_by_class',
    'scrape_url_direct',
    'fetch_webpage_direct',
    'parse_html_direct',
    'extract_text_direct',
    'find_elements_direct',
    'extract_product_details',
    'ProtectedScraper',
    'get_protected_scraper'
]

