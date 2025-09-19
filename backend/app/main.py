from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from GoogleNews import GoogleNews
from transformers import pipeline

app = FastAPI(title="Global News Tracker")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

googlenews = GoogleNews(lang="en", period="1d")
summarizer = pipeline("summarization", model="t5-small")

VALID_CATEGORIES = {
    "trending": "Top Stories",
    "politics": "Politics",
    "sports": "Sports",
    "technology": "Technology",
    "weather": "Weather",
    "health": "Health",
    "entertainment": "Entertainment",
    "science": "Science",
    "world": "World"
}


@app.get("/news/{category}")
def get_news(category: str):
    category = category.lower()
    if category not in VALID_CATEGORIES:
        return {
            "error": f"Invalid category. Choose from {list(VALID_CATEGORIES.keys())}"
        }

    googlenews.clear()
    googlenews.search(VALID_CATEGORIES[category])
    results = googlenews.result()[:10]

    news_items = []
    for r in results:
        desc = r.get("desc", "")
        summary = ""
        if desc:
            # Summarize the description
            summary_full = summarizer(desc, max_length=200, min_length=50, do_sample=False)[0]['summary_text']
            sentences = summary_full.split('.')
            summary = ".".join(sentences[:4])
            if len(sentences) > 4:
                summary += "."

        news_items.append({
            "title": r.get("title", "No Title"),
            "desc": summary,
            "link": r.get("link", ""),
            "date": r.get("date", ""),
            "media": r.get("img", "")
        })

    return {
        "category": category,
        "articles": news_items
    }