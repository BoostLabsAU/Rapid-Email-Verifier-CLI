import csv
import sys
import json
import os
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

API_URL = "https://rapid-email-verifier.fly.dev/api/validate/batch"

def process_batch(batch_rows, email_column):
    emails = [row[email_column] for row in batch_rows if email_column in row and row[email_column]]
    if not emails:
        return batch_rows, []
        
    try:
        response = requests.post(API_URL, json={'emails': emails}, timeout=60)
        if response.status_code == 200:
            return batch_rows, response.json().get('results', [])
        else:
            print(f"\n[!] Error {response.status_code} from API: {response.text}")
            return batch_rows, [{'email': e, 'status': 'API_ERROR'} for e in emails]
    except Exception as e:
        print(f"\n[!] Exception for batch: {e}")
        return batch_rows, [{'email': e, 'status': 'API_EXCEPTION'} for e in emails]

def main():
    print("="*50)
    print("      Rapid Email Verifier CLI Tool")
    print("="*50)
    
    parser = argparse.ArgumentParser(description="Batch validate emails from a CSV file.")
    parser.add_argument('filename', nargs='?', help='The CSV file containing the emails to validate.')
    args = parser.parse_args()

    input_file = args.filename

    # Interactive Fallback if no argument is provided
    if not input_file:
        default_file = "email_list.csv"
        if os.path.exists(default_file):
            print(f"[*] Found default file '{default_file}'. Using it.")
            input_file = default_file
        else:
            input_file = input("Please enter the name of your CSV file (e.g., list.csv): ").strip()

    if not input_file or not os.path.exists(input_file):
        print(f"\n[!] Error: The file '{input_file}' was not found.")
        input("Press Enter to exit...")
        sys.exit(1)

    print(f"\n[*] Reading '{input_file}'...")

    rows = []
    email_column = None
    
    with open(input_file, 'r', encoding='utf-8', errors='replace') as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        
        if not fieldnames:
            print("\n[!] Error: CSV file appears to be empty or malformed.")
            input("Press Enter to exit...")
            sys.exit(1)
            
        # Try to auto-detect the email column
        possible_email_cols = ['email', 'Email', 'EMAIL', 'Subscriber', 'subscriber', 'Email Address']
        for col in possible_email_cols:
            if col in fieldnames:
                email_column = col
                break
                
        # If not found automatically, ask the user
        if not email_column:
            print(f"[*] Columns found: {', '.join(fieldnames)}")
            email_column = input("Please enter the exact name of the column containing the emails: ").strip()
            if email_column not in fieldnames:
                print(f"\n[!] Error: Column '{email_column}' not found in CSV.")
                input("Press Enter to exit...")
                sys.exit(1)

        print(f"[*] Using '{email_column}' as the email column.")
        
        for row in reader:
            if row.get(email_column):
                rows.append(row)
    
    batches = [rows[i:i+100] for i in range(0, len(rows), 100)]
    print(f"[*] Total valid rows: {len(rows)}")
    print(f"[*] Total batches to process: {len(batches)}\n")

    clean_rows = []
    junk_rows = []

    print("Progress: [", end="", flush=True)

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(process_batch, batch, email_column): batch for batch in batches}
        
        count = 0
        for future in as_completed(futures):
            count += 1
            print("=", end="", flush=True)
            batch_rows, results = future.result()
            
            result_map = {res.get('email'): res for res in results}
            
            for row in batch_rows:
                email = row[email_column]
                res = result_map.get(email, {})
                status = res.get('status', 'ERROR')
                
                if status == 'VALID':
                    clean_rows.append(row)
                else:
                    row_copy = row.copy()
                    row_copy['JunkReason'] = status
                    junk_rows.append(row_copy)

    print("] Done!\n")

    base_name = os.path.splitext(os.path.basename(input_file))[0]
    clean_file = f"{base_name}_Cleaned.csv"
    junk_file = f"{base_name}_Junk.csv"

    print(f"[*] Clean emails: {len(clean_rows)}")
    print(f"[*] Junk/Invalid/Error emails: {len(junk_rows)}\n")

    # Write clean
    with open(clean_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clean_rows)
        
    # Write junk
    junk_fieldnames = list(fieldnames) + ['JunkReason']
        
    with open(junk_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=junk_fieldnames)
        writer.writeheader()
        writer.writerows(junk_rows)
        
    print(f"[*] Saved clean emails to: {clean_file}")
    print(f"[*] Saved junk emails to:  {junk_file}")
    print("="*50)
    print("Thank you for using Rapid Email Verifier CLI!")
    print("API provided by Rapid Email Verifier: https://rapid-email-verifier.fly.dev/")
    print("\nIf this tool helped you, please support the creator of the free API!")
    print("☕ Buy them a coffee: https://buymeacoffee.com/codeonbrew")
    print("🐦 Connect on X:       https://x.com/CodeOnBrew")
    print("="*50)
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
