import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001", google_api_key=os.getenv("GEMINI_API_KEY"))
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=os.getenv("GEMINI_API_KEY"))

def extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict))
    return str(content)

print("Startup News RAG — ask anything about recent Indian startup funding/layoffs news.")
print("Type 'quit' to exit.\n")

while True:
    question = input("You: ").strip()
    if question.lower() in ("quit", "exit"):
        break
    if not question:
        continue

    docs = vectorstore.max_marginal_relevance_search(question, k=4, fetch_k=15)
    context = "\n\n".join([f"[{d.metadata['source']}] {d.page_content}" for d in docs])
    prompt = f"""Answer using ONLY the context below. If it doesn't contain the answer, say so.

Context:
{context}

Question: {question}

Answer:"""
    response = llm.invoke(prompt)
    print(f"\nAssistant: {extract_text(response.content)}")
    print(f"\nSources: {', '.join(set(d.metadata['title'] for d in docs))}\n")