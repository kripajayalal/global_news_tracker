import streamlit as st
import requests

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

# Categories
CATEGORIES = [
    "Trending",
    "Politics",
    "Sports",
    "Technology",
    "Weather",
    "Health",
    "Entertainment",
    "Science",
    "World",
]

# Page config
st.set_page_config(page_title="Global News Tracker", layout="wide")

# Sidebar
st.sidebar.title("Select a Category")
selected_category = st.sidebar.radio("Categories", CATEGORIES, label_visibility="collapsed")

# Header with dynamic CSS
st.markdown("""
    <style>
        [data-testid="stSidebarNavCollapseButton"] {
            display: none;
        }

        /* Main header styling */
        .main-header {
            position: fixed;
            top: 0;
            background-color: #0e1117;
            padding: 3rem 1rem 2rem 1rem;
            z-index: 1500;
            border-bottom: 1px solid #444;
            width: 100%;
            transition: all 0.3s ease;
        }

        /* Default: sidebar open (push content to right) */
        section[data-testid="stSidebar"][aria-expanded="true"] ~ section.main .main-header {
            margin-left: 20rem;  /* same as sidebar width */
            width: calc(100% - 20rem);
        }

        /* When sidebar is collapsed */
        section[data-testid="stSidebar"][aria-expanded="false"] ~ section.main .main-header {
            margin-left: 0;
            width: 100%;
        }

        /* Spacer below header */
        .content-spacer {
            height: 180px;
        }
    </style>
    <div class="main-header">
        <h1 style='text-align: left;'>
            🌍 Global News Tracker
        </h1>
        <p style='text-align: left;'>
            Stay updated with the latest global news, categorized for you!
        </p>
    </div>
    <div class="content-spacer"></div>
""", unsafe_allow_html=True)

# Placeholder for news
news_placeholder = st.empty()

# Spinner styling
st.markdown("""
<style>
.stSpinner {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
}
</style>""", unsafe_allow_html=True)

# Fetch news
with st.spinner("Fetching news..."):
    try:
        response = requests.get(f"{BACKEND_URL}/news/{selected_category.lower()}")
        news_placeholder.empty()
        with news_placeholder.container():
            if response.status_code == 200:
                data = response.json()

                if "articles" in data and data["articles"]:
                    st.subheader(f"📰 Top 10 News in {selected_category}")

                    for idx, article in enumerate(data["articles"], start=1):
                        title = article.get("title", "No title")
                        desc = article.get("desc", "")
                        link = article.get("link", "#")
                        date = article.get("date", "")

                        # Expandable article card
                        with st.expander(f"{idx}. {title}"):
                            st.write(f"🗓️ {date}")
                            if desc:
                                st.write(desc)
                            else:
                                st.write("No summary available.")
                            # if link and link != "#":
                            #     st.markdown(f"[🔗 Read more]({link})", unsafe_allow_html=True)

                else:
                    st.error("⚠️ No articles found for this category.")
            else:
                st.error("❌ Failed to fetch news from backend.")

    except Exception as e:
        st.error(f"❌ Error: {e}")
