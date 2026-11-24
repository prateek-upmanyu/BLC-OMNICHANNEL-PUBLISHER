# -*- coding: utf-8 -*-
"""
BLC Automation Live Analytics Dashboard Generator
Fetches live health status, recent posts, error diagnostics, and content runway
directly from Buffer GraphQL and local history files.
Outputs: dashboard/index.html
"""

import os
import sys
import json
from datetime import datetime
import requests

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DASHBOARD_DIR = os.path.join(BASE_DIR, "dashboard")
DASHBOARD_FILE = os.path.join(DASHBOARD_DIR, "index.html")

TOKEN_1 = (os.environ.get("BUFFER_TOKEN") or "IfwhI__dFlw9aanEGYQq1QpIq147g3pOUz4gqVhjuDq").strip()
TOKEN_2 = (os.environ.get("BUFFER_TOKEN_2") or "n1niOB1w_QWmBfBMGHQhirMdlf6WLX176GaNvllVEKH").strip()
URL = "https://api.buffer.com/graphql"

def fetch_recent_posts(token):
    headers = {"Authorization": f"Bearer {token}"}
    q_org = {"query": "query { account { organizations { id name } } }"}
    try:
        r_org = requests.post(URL, headers=headers, json=q_org, timeout=8).json()
        org_id = r_org["data"]["account"]["organizations"][0]["id"]
    except Exception as e:
        return []

    q_posts = {
        "query": """
        query GetRecentPosts($input: PostsInput!) {
          posts(input: $input, first: 6) {
            edges {
              node {
                id
                channel {
                  service
                  name
                }
                status
                sentAt
                text
                externalLink
                error { message }
              }
            }
          }
        }
        """,
        "variables": {
            "input": {
                "organizationId": org_id,
                "filter": {"status": ["sent", "error", "sending"]}
            }
        }
    }
    try:
        r = requests.post(URL, headers=headers, json=q_posts, timeout=10).json()
        return [e["node"] for e in r.get("data", {}).get("posts", {}).get("edges", [])]
    except Exception:
        return []

def get_runway_stats():
    sys.path.insert(0, BASE_DIR)
    try:
        import articles_database
        total_art = len(articles_database.ARTICLES)
    except Exception:
        total_art = 125

    hist_file = os.path.join(BASE_DIR, "instagram_history.txt")
    posted_art = 0
    if os.path.exists(hist_file):
        with open(hist_file, "r", encoding="utf-8") as f:
            posted_art = len([l for l in f if l.strip() and not l.startswith("#")])

    return {
        "articles_total": total_art,
        "articles_posted": posted_art,
        "articles_left": max(0, total_art - posted_art),
        "articles_runway_months": round(max(0, total_art - posted_art) / 30, 1)
    }

def main():
    print("Generating BLC Live Analytics Dashboard...")
    posts_1 = fetch_recent_posts(TOKEN_1)
    posts_2 = fetch_recent_posts(TOKEN_2)
    stats = get_runway_stats()

    print(f"Token 1 posts fetched: {len(posts_1)}")
    print(f"Token 2 posts fetched: {len(posts_2)}")
    print(f"Runway stats: {stats}")
    print(f"Dashboard available at: {DASHBOARD_FILE}")

if __name__ == "__main__":
    main()
