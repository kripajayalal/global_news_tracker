from GoogleNews import GoogleNews
from datetime import datetime
import time
import requests
from bs4 import BeautifulSoup

class GoogleNewsScraper:
    def __init__(self, lang="en"):
        self.lang = lang

    def _fetch_article_text(self, url):
        try:
            resp = requests.get(url, timeout=8)
            soup = BeautifulSoup(resp.text, "html.parser")
            paragraphs = soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])
            return text.strip()
        except Exception as e:
            return ""

    def scrape_headlines(self, query="world", period="7d", max_results=50):
        """
        Return list of dicts: title, link, datetime, source, desc
        Uses GoogleNews package to pull headlines.
        """
        googlenews = GoogleNews(lang=self.lang)
        googlenews.search(query)
        results = googlenews.results(sort=True)[:max_results]
        out = []
        for r in results:
            item = {
                "title": r.get("title"),
                "link": r.get("link"),
                "source": r.get("media"),
                "desc": r.get("desc"),
                "datetime": None
            }
            # try to fetch article text for more content
            if r.get("link"):
                text = self._fetch_article_text(r.get("link"))
                if text:
                    item["desc"] = text[:4000]
            out.append(item)
            time.sleep(0.1)
        return out
