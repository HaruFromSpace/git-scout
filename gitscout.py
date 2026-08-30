#!/usr/bin/env python3
# git-scout.py - quick script to hunt down leaked secrets on github
# good for bug bounties or just poking around

import argparse
import requests
import sys
import time

def hunt(token, query, limit):
    print(f"[*] locking in... Hunting for: {query}")
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    # search code api
    url = f"https://api.github.com/search/code?q={query}"
    
    try:
        req = requests.get(url, headers=headers)
        if req.status_code == 403:
            print("[!] got rate limited or bad token. github says no.")
            return
            
        data = req.json()
    except Exception as e:
        print(f"[!] broke something: {e}")
        return

    items = data.get("items", [])
    
    if not items:
        print("[-] nothing found.")
        return
        
    found_count = 0
    
    # loop through the junk
    for item in items:
        if found_count >= limit:
            break
            
        repo = item.get("repository", {}).get("full_name", "unknown/repo")
        file_url = item.get("html_url", "")
        
        print(f"\n[+] [REPO] {repo}")
        print(f" -> [MATCH] {file_url}")
        
        found_count += 1
        
        # slow down so github doesnt ban us
        time.sleep(0.5)
        
    print(f"\n[*] Sweep complete. Found {found_count} leaks.")

def main():
    parser = argparse.ArgumentParser(description="git-scout - github leak finder")
    parser.add_argument("token", help="your github personal access token (required for API limits)")
    parser.add_argument("-q", "--query", default="AKIA", help='query to search for (default: "AKIA" for AWS keys)')
    parser.add_argument("-l", "--limit", type=int, default=50, help="max number of results to fetch (default: 50)")
    
    args = parser.parse_args()
    
    try:
        hunt(args.token, args.query, args.limit)
    except KeyboardInterrupt:
        print("\n[!] stopped by user.")

if __name__ == "__main__":
    main()
