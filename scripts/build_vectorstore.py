import os
import json
import time
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

with open("data/raw/articles.json", "r", encoding="utf-8") as f:
    articles = json.load(f)

documents = []
for a in articles:
    text_parts = [a.get("title", ""), a.get("description", "") or "", a.get("content", "") or ""]
    full_text = "\n".join([t for t in text_parts if t])
    if len(full_text) < 30:
        continue
    documents.append(Document(
        page_content=full_text,
        metadata={
            "title": a.get("title", ""),
            "source": a.get("source", {}).get("name", "Unknown"),
            "url": a.get("url", ""),
            "published": a.get("publishedAt", "")
        }
    ))

print(f"Documents built: {len(documents)}")

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(documents)
print(f"Chunks after splitting: {len(chunks)}")

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)

BATCH_SIZE = 15
for start in range(0, len(chunks), BATCH_SIZE):
    batch = chunks[start:start + BATCH_SIZE]
    attempts = 0
    while attempts < 3:
        attempts += 1
        try:
            vectorstore.add_documents(batch)
            print(f"Chunks {start}-{start+len(batch)}: added successfully")
            break
        except Exception as e:
            if "429" in str(e):
                print(f"Chunks {start}-{start+len(batch)}: rate limited, waiting 60s (attempt {attempts}/3)")
                time.sleep(60)
            else:
                print(f"Chunks {start}-{start+len(batch)}: failed ({str(e)[:150]})")
                break
    time.sleep(5)

print("\nVector store built and saved to chroma_db/")