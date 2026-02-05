import requests
import hashlib

def load_data(base_url, params):

    response = requests.get(base_url, params=params)
    data = response.json()
    print(f"Total articles fetched from API: {data.get('totalResults', 0)}")
    articles = []
    
    for article in data.get("articles", []):

        source = article.get("source", {})
        source_name = source.get("name") or "Unknown Source"

        author = article.get("author") or "Unknown Author"
        title = article.get("title") or " "
        description = article.get("description") or " "
        url = article.get("url") or "No URL"
        published_at = article.get("publishedAt") or " "

        url_bytes = url.encode("utf-8")
        article_id = hashlib.md5(url_bytes).hexdigest()

        articles.append({
            "id": article_id,
            "text": f"{title}. {description}",
            "metadata": {
                "source": source_name,
                "author": author,
                "url": url,
                "published_at": published_at
            }
        })

    return articles