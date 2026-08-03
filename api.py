from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
import anthropic

load_dotenv()

app = FastAPI(title="TaskFlow Docs Assistant API")

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
chroma_client = chromadb.PersistentClient(path="./chroma_db")
embedding_fn = embedding_functions.DefaultEmbeddingFunction()
collection = chroma_client.get_collection(
    name="taskflow_docs",
    embedding_function=embedding_fn
)

class Question(BaseModel):
    question: str

@app.get("/")
def root():
    return {"status": "TaskFlow Docs Assistant API is running"}

@app.post("/ask")
def ask_question(payload: Question):
    results = collection.query(query_texts=[payload.question], n_results=3)
    retrieved_chunks = results["documents"][0]
    sources = [meta["source"] for meta in results["metadatas"][0]]
    context = "\n\n---\n\n".join(retrieved_chunks)

    prompt = f"""Answer the question using ONLY the context below.
If the answer isn't in the context, say so clearly.

Context:
{context}

Question: {payload.question}

Answer:"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "question": payload.question,
        "answer": response.content[0].text,
        "sources": list(set(sources))
    }

if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)