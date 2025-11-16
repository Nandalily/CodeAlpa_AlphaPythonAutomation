#!/usr/bin/env python3
import pandas as pd

# Read the emails from the text file
emails = []
with open('data/output/emails.txt', 'r') as f:
    for line in f:
        line = line.strip()
        if line and '@' in line and not line.startswith('=') and not line.startswith('Extracted'):
            emails.append(line)

print(f"Found {len(emails)} emails to save to CSV")
print("Emails:", emails)

# Save to CSV using pandas
if emails:
    df = pd.DataFrame(emails, columns=['email_address'])
    df.to_csv('data/output/emails_fixed.csv', index=False)
    print("Fixed CSV created: data/output/emails_fixed.csv")
    
    # Also fix the original emails.csv
    df.to_csv('data/output/emails.csv', index=False)
    print("Original emails.csv fixed")
