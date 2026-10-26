#!/usr/bin/env python3
# git-scout.py - quick script to hunt down leaked secrets on github
# good for bug bounties or just poking around

import argparse
import os
import requests
import sys
import time

def hunt(token, query, limit):
    print(f"[*] locking in... Hunting for: {query}")
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    # search code api (max 100 results per page)
    url = "https://api.github.com/search/code"
    params = {"q": query, "per_page": min(limit, 100)}
    
    try:
        req = requests.get(url, headers=headers, params=params)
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
        
    print(f"\n[*] Sweep complete. {found_count} matching files to review.")

def main():
    parser = argparse.ArgumentParser(description="git-scout - github leak finder")
    parser.add_argument("token", nargs="?", default=os.environ.get("GITHUB_TOKEN"),
                        help="github personal access token (default: the GITHUB_TOKEN env variable)")
    parser.add_argument("-q", "--query", default="AKIA", help='query to search for (default: "AKIA" for AWS keys)')
    parser.add_argument("-l", "--limit", type=int, default=50, help="max number of results to fetch (default: 50, max: 100)")
    
    args = parser.parse_args()
    if not args.token:
        parser.error("no token given. set GITHUB_TOKEN or pass it as an argument")
    
    try:
        hunt(args.token, args.query, args.limit)
    except KeyboardInterrupt:
        print("\n[!] stopped by user.")

if __name__ == "__main__":
    main()
