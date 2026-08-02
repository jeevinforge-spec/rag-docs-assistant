import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb
from chromadb.utils import embedding_functions

# Manually load all markdown files from docs/
docs_folder = "docs"
documents = []
for filename in os.listdir(docs_folder):
    if filename.endswith(".md"):
        filepath = os.path.join(docs_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            documents.append({"content": content, "source": filename})

print(f"Loaded {len(documents)} documents")

# Split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

all_chunks = []
for doc in documents:
    pieces = splitter.split_text(doc["content"])
    for piece in pieces:
        all_chunks.append({"content": piece, "source": doc["source"]})

print(f"Split into {len(all_chunks)} chunks")

# Set up Chroma (local, persistent)
client = chromadb.PersistentClient(path="./chroma_db")
embedding_fn = embedding_functions.DefaultEmbeddingFunction()

collection = client.get_or_create_collection(
    name="taskflow_docs",
    embedding_function=embedding_fn
)

# Add chunks to the collection
for i, chunk in enumerate(all_chunks):
    collection.add(
        documents=[chunk["content"]],
        ids=[f"chunk_{i}"],
        metadatas=[{"source": chunk["source"]}]
    )

print(f"Stored {len(all_chunks)} chunks in ChromaDB")