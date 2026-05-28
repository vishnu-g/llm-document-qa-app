# LLM Document Q&A App

Production-ready RAG application using FastAPI, React, LangChain, and ChromaDB.

## Features
- PDF Upload
- Semantic Search
- RAG Pipeline
- Chat Interface
- Source Citations
- Docker Support

## Run Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run Frontend
```bash
cd frontend
npm install
npm run dev
```