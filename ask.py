import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

chroma_client = chromadb.PersistentClient(path="./chroma_db")
embedding_fn = embedding_functions.DefaultEmbeddingFunction()
collection = chroma_client.get_collection(
    name="taskflow_docs",
    embedding_function=embedding_fn
)

def ask(question, n_results=3):
    # Step 1: Retrieve relevant chunks
    results = collection.query(
        query_texts=[question],
        n_results=n_results
    )
    retrieved_chunks = results["documents"][0]
    sources = [meta["source"] for meta in results["metadatas"][0]]

    context = "\n\n---\n\n".join(retrieved_chunks)

    # Step 2: Ask Claude, grounded in retrieved context
    prompt = f"""Answer the question using ONLY the context below. 
If the answer isn't in the context, say so clearly.

Context:
{context}

Question: {question}

Answer:"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )

    print(f"\nQ: {question}")
    print(f"\nA: {response.content[0].text}")
    print(f"\n(Sources: {', '.join(set(sources))})")

if __name__ == "__main__":
    print("TaskFlow Docs Assistant (type 'quit' to exit)\n")
    while True:
        user_question = input("Ask a question: ")
        if user_question.lower() == "quit":
            break
        ask(user_question)
        print("\n" + "="*60 + "\n")