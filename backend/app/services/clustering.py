from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from transformers import pipeline

# Initialize summarizer
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def cluster_and_summarize(news_items, num_clusters=10):
    """
    news_items: list of dicts with 'title', 'link', 'desc'
    """
    if not news_items:
        return []

    # Use title + description for clustering
    documents = [
        (item.get("title", "") + ". " + item.get("desc", ""))
        for item in news_items
    ]

    # TF-IDF vectorization
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(documents)

    # Force 10 clusters
    kmeans = KMeans(n_clusters=min(num_clusters, len(news_items)), random_state=42)
    labels = kmeans.fit_predict(X)

    clustered_news = {}
    for idx, label in enumerate(labels):
        clustered_news.setdefault(label, []).append(news_items[idx])

    results = []
    for cluster_id, items in clustered_news.items():
        # Combine text for summarization
        combined_text = " ".join([
            (i.get("title", "") + ". " + i.get("desc", ""))
            for i in items
        ]).strip()

        # Fallback if no text
        if not combined_text:
            summary = "No content available"
        else:
            try:
                summary_out = summarizer(
                    combined_text,
                    max_length=100,
                    min_length=30,
                    do_sample=False
                )
                summary = summary_out[0]["summary_text"]
            except Exception as e:
                print(f"Summarizer failed for cluster {cluster_id}:", e)
                summary = combined_text[:200]  # fallback snippet

        # Store result
        results.append({
            "cluster_id": cluster_id,
            "summary": summary,
            "articles": items  # original news for 'Read more'
        })

    return results
