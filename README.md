## Status
✅ Working RAG pipeline: ingests markdown docs, embeds and stores them 
in ChromaDB, retrieves relevant context, and generates grounded answers via Claude

## Live Demo
🌐 https://rag-docs-assistant.onrender.com/docs
(Note: free-tier hosting — first request after inactivity may take 30-50s to wake up)

## How it works
1. `ingest.py` — loads docs, splits into chunks, embeds and stores in ChromaDB
2. `ask.py` — takes a question, retrieves the most relevant chunks by 
   semantic similarity, and asks Claude to answer using only that context

## Tech Stack
- Python
- ChromaDB (vector database)
- LangChain Text Splitters
- Claude API (Anthropic)