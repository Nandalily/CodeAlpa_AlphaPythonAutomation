#!/usr/bin/env python3
"""
Web Scraper Script
Scrapes title from a webpage and saves it.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import argparse
import os

class WebScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
    
    def scrape_title(self, url: str) -> str:
        """Scrape title from webpage"""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            title = soup.title.string if soup.title else "No title found"
            
            return title.strip()
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            return None
    
    def save_title(self, url: str, title: str, output_file: str):
        """Save scraped title to file"""
        try:
            data = {
                'url': [url],
                'title': [title],
                'timestamp': [datetime.now().isoformat()]
            }
            
            df = pd.DataFrame(data)
            
            if os.path.exists(output_file):
                existing_df = pd.read_csv(output_file)
                df = pd.concat([existing_df, df], ignore_index=True)
            
            df.to_csv(output_file, index=False)
            print(f"Title saved to {output_file}")
            
        except Exception as e:
            print(f"Error saving title: {e}")

def main():
    parser = argparse.ArgumentParser(description='Scrape webpage title')
    parser.add_argument('url', help='URL to scrape')
    parser.add_argument('-o', '--output', help='Output CSV file', default='scraped_titles.csv')
    
    args = parser.parse_args()
    
    scraper = WebScraper()
    title = scraper.scrape_title(args.url)
    
    if title:
        print(f"Title found: {title}")
        scraper.save_title(args.url, title, args.output)
    else:
        print("Failed to scrape title")

if __name__ == "__main__":
    main()
