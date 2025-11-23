import requests
from newspaper import Article
from bs4 import BeautifulSoup

def extract_text_from_url(url: str) -> str:
    # Try newspaper3k first
    try:
        article = Article(url)
        article.download()
        article.parse()
        if article.text.strip() != "":
            return article.text
    except:
        pass

    # 🔁 Fallback to BeautifulSoup scraping
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
        }
        r = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        # Remove script/style elements
        for s in soup(["script", "style", "nav", "header", "footer", "form"]):
            s.extract()

        text = soup.get_text(separator=" ")
        text = " ".join(text.split())  # clean spacing
        return text if len(text) > 200 else ""  # avoid garbage texts

    except:
        return ""
