import requests
from bs4 import BeautifulSoup
from random import uniform
from typing import Optional

def simulate_scrape_price(url: str) -> Optional[float]:
    """
    Simula o Web Scraping de uma URL e retorna um preço aleatório.
    Em um cenário real, esta função faria o parse do HTML.
    """
    return round(uniform(0.5, 10000), 2)
