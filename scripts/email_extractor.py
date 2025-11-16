#!/usr/bin/env python3
"""
Email Extractor Script
Extracts email addresses from text files and saves them to a new file.
"""

import re
import os
import pandas as pd
from pathlib import Path
from typing import List, Set
import argparse

class EmailExtractor:
    def __init__(self):
        self.email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        
    def extract_emails_from_text(self, text: str) -> Set[str]:
        """Extract unique email addresses from text using regex"""
        try:
            emails = re.findall(self.email_pattern, text)
            return set(emails)
        except Exception as e:
            print(f"Error extracting emails: {e}")
            return set()
    
    def read_file(self, file_path: str) -> str:
        """Read file content with error handling"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")
            return ""
        except Exception as e:
            print(f"Error reading file: {e}")
            return ""
    
    def save_emails_to_file(self, emails: Set[str], output_path: str):
        """Save emails to file"""
        try:
            with open(output_path, 'w', encoding='utf-8') as file:
                file.write("Extracted Email Addresses:\n")
                file.write("=" * 30 + "\n")
                for email in sorted(emails):
                    file.write(f"{email}\n")
            print(f"Emails saved to {output_path}")
        except Exception as e:
            print(f"Error saving to text file: {e}")
    
    def process_file(self, input_file: str, output_file: str):
        """Main method to process the file and extract emails"""
        print(f"Processing file: {input_file}")
        
        content = self.read_file(input_file)
        if not content:
            print("No content found in file.")
            return
        
        emails = self.extract_emails_from_text(content)
        
        if emails:
            print(f"Found {len(emails)} unique email addresses:")
            for email in sorted(emails):
                print(f"  - {email}")
            
            self.save_emails_to_file(emails, output_file)
        else:
            print("No email addresses found in the file.")

def main():
    parser = argparse.ArgumentParser(description='Extract email addresses from text file')
    parser.add_argument('input_file', help='Path to input text file')
    parser.add_argument('-o', '--output', help='Output file path', default='extracted_emails.txt')
    
    args = parser.parse_args()
    
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    
    extractor = EmailExtractor()
    extractor.process_file(args.input_file, args.output)

if __name__ == "__main__":
    main()
