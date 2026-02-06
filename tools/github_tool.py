import os
import requests

class GitHubTool:
    _cache = {}  # Simple cache

    @staticmethod
    def search(query="language:python", sort="stars", limit=3):
        cache_key = f"{query}_{sort}_{limit}"
        if cache_key in GitHubTool._cache:
            return GitHubTool._cache[cache_key]
        
        url = "https://api.github.com/search/repositories"

        headers = {
            "Authorization": f"Bearer {os.getenv('GITHUB_TOKEN')}",
            "Accept": "application/vnd.github+json"
        }

        params = {
            "q": query,
            "sort": sort,
            "order": "desc",
            "per_page": limit
        }

        response = requests.get(url, headers=headers, params=params, timeout=30)
        response.raise_for_status()

        items = response.json()["items"]

        result = [
            {
                "name": repo["name"],
                "stars": repo["stargazers_count"],
                "url": repo["html_url"],
                "description": repo["description"]
            }
            for repo in items
        ]
        GitHubTool._cache[cache_key] = result
        return result
