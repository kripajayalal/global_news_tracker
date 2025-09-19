from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_cluster(texts):
    if not texts:
        return "No summary available"
    
    # Join all news titles/descriptions
    combined_text = " ".join(texts).strip()
    
    # If too short, just return raw text
    if len(combined_text.split()) < 15:
        return combined_text
    
    try:
        summary = summarizer(
            combined_text,
            max_length=100,
            min_length=25,
            do_sample=False
        )
        return summary[0]['summary_text']
    except Exception as e:
        print("Summarization error:", e)
        return combined_text  # fallback
