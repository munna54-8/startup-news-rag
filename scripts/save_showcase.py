import json

qa_pairs = [
    {"q": "What Indian startups have raised funding recently?",
     "a": "Cred (fintech) raised $900 million. Sarvam (AI) raised $234 million, becoming India's newest AI unicorn. Swish (quick food delivery) is in talks for a $20-50 million round.",
     "sources": ["ETtech Deals Digest (Times of India)", "TechCrunch", "Moneycontrol"]},
    {"q": "Have there been any layoffs at Indian startups recently?",
     "a": "The available articles only briefly reference \"tech's quiet job cuts\" without specifics — the system correctly declined to speculate beyond what the sources support.",
     "sources": ["Times of India"]},
    {"q": "What is happening with India's tech IPO market?",
     "a": "CarDekho is accelerating its IPO plans. Flipkart launched a second ESOP liquidity event ahead of a potential IPO, letting employees encash up to 5% of vested stock.",
     "sources": ["Times of India", "BusinessLine"]},
    {"q": "Which sectors are seeing the most startup funding activity in India right now?",
     "a": "Investors are favoring infrastructure and deep-tech over consumer businesses, with strong VC interest in AI. Fundamentum launched a ₹2,200-crore fund specifically targeting AI and Series B opportunities.",
     "sources": ["Times of India", "BusinessLine"]}
]

with open("data/clean/showcase_qa.json", "w", encoding="utf-8") as f:
    json.dump(qa_pairs, f, ensure_ascii=False, indent=2)

print("Saved showcase Q&A pairs")