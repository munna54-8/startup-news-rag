import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_chroma import Chroma

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)
vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=os.getenv("GEMINI_API_KEY"))

def extract_text(response_content):
    if isinstance(response_content, str):
        return response_content
    if isinstance(response_content, list):
        return " ".join(block.get("text", "") for block in response_content if isinstance(block, dict))
    return str(response_content)

def ask(question, k=4):
    docs = vectorstore.max_marginal_relevance_search(question, k=k, fetch_k=15)
    context = "\n\n".join([f"[{d.metadata['source']}] {d.page_content}" for d in docs])

    prompt = f"""Answer the question using ONLY the context below. If the context doesn't contain the answer, say so clearly.

Context:
{context}

Question: {question}

Answer:"""

    response = llm.invoke(prompt)
    answer = extract_text(response.content)

    print(f"\nQ: {question}")
    print(f"A: {answer}")
    print(f"\nSources used:")
    for d in docs:
        print(f"  - {d.metadata['title']} ({d.metadata['source']})")

ask("What Indian startups have raised funding recently?")
ask("Have there been any layoffs at Indian startups recently?")
ask("What is happening with India's tech IPO market?")
ask("Which sectors are seeing the most startup funding activity in India right now?")