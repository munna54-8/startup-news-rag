# Indian Startup News RAG Assistant

## Problem
Rather than another dashboard, this project builds a working Q&A system: ask natural-language questions about Indian startup funding and layoffs, and get answers grounded in and cited from real, freshly-collected news articles — not the model's own (possibly outdated) training knowledge.

## Data source & collection method
68 articles collected via NewsAPI.org's free developer tier across 5 targeted search queries (funding, layoffs, fintech, Series A, acquisitions), covering the past 30 days of Indian startup news.

## Approach
- NewsAPI.org to collect real-time news articles
- LangChain to orchestrate the pipeline
- Text chunked with RecursiveCharacterTextSplitter (500 chars, 50 overlap) into 104 chunks
- Gemini's `gemini-embedding-001` to embed each chunk into a vector representation
- ChromaDB as the local vector store
- Maximum Marginal Relevance (MMR) retrieval — not plain similarity search — to ensure retrieved context comes from diverse sources rather than repeatedly pulling chunks from the same single article
- Gemini Flash to generate answers strictly from retrieved context, with explicit instructions to decline rather than guess when context is insufficient

## Key findings (as a working demo)
- The system correctly named specific companies and figures (Cred's $900M round, Sarvam's $234M raise) directly from source articles
- When asked about 2025 data — outside the collection window — it correctly declined rather than fabricating an answer, demonstrating grounded (not hallucinated) responses
- Diversity-aware retrieval (MMR) fixed an early issue where naive similarity search pulled all context from a single repeated article

## Limitations
NewsAPI's free tier only provides articles from the past 30 days, so this is a snapshot in time, not a historical archive. Answers are only as good as what's in the 68 collected articles — a real production system would run continuous collection.

## Tools
Python, LangChain, Google Gemini API (embeddings + generation), ChromaDB, NewsAPI.org

## Live demo
This project is best experienced by running `scripts/chat.py` locally to ask your own questions — the dashboard shows a fixed transcript since a live LLM chat can't run inside a static page. https://munna54-8.github.io/startup-news-rag/dashboard/startup_rag_dashboard.html