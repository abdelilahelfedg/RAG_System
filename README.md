# Hybrid RAG System for Sports Question Answering ⚽🤖

## 📌 Project Overview

This project implements a **Hybrid Retrieval-Augmented Generation (RAG)** system designed for **question answering over sports news articles**.  
The system combines **lexical search (BM25)** and **semantic search (Vector Search)** to retrieve relevant documents, then leverages a **Large Language Model (LLM)** to generate answers **strictly grounded in the retrieved context**.

The solution follows best practices in **Data Engineering**, **Information Retrieval**, and **Applied AI**, with a clear separation between **offline indexing** and **online inference**.

---

## 🎯 Key Objectives

- Build a **hybrid retrieval pipeline** combining keyword-based and semantic search
- Automate data ingestion and embedding generation
- Ensure **faithful, context-based answers** using a local LLM
- Design a modular, maintainable, and GitHub-ready codebase

---

## 🧠 System Architecture

**Offline phase (Indexing):**
1. Data collection from **NewsAPI**
2. Text preprocessing and document creation
3. Embedding generation using **Ollama (nomic-embed-text)**
4. Persistent storage in **ChromaDB**

**Online phase (Inference):**
1. User question input
2. Hybrid retrieval:
   - BM25 keyword search
   - Vector similarity search
3. Context fusion
4. Answer generation using **Mistral LLM**, constrained to retrieved context

---

## 🛠️ Tech Stack

- **Programming Language**: Python 3.13
- **Data Source**: NewsAPI
- **Embeddings**: Ollama – `nomic-embed-text`
- **LLM**: Ollama – `mistral`
- **Vector Database**: ChromaDB (persistent)
- **Keyword Search**: BM25 (`rank-bm25`)
- **NLP Utilities**: NLTK
- **Environment Management**: python-dotenv

---

## 📁 Project Structure

```bash
rag-hybrid-sports-qa/
│
├── data/
│   └── chroma_db/              # Persistent ChromaDB storage
│
├── src/
│   ├── config.py               # Global configuration
│   ├── data_loader.py          # NewsAPI data ingestion
│   ├── embeddings.py           # Embedding generation
│   ├── vectorstore.py          # ChromaDB interface
│   │
│   ├── retrieval/
│   │   ├── bm25.py             # BM25 keyword search
│   │   ├── vector_search.py    # Vector similarity search
│   │   └── hybrid.py           # Hybrid fusion logic
│   │
│   ├── rag/
│   │   ├── prompt.py           # RAG prompt template
│   │   └── qa.py               # LLM-based QA
│   │
│   └── chat.py                 # Interactive RAG chat
│
├── scripts/
│   └── build_index.py          # Offline indexing pipeline
│
├── .env                        # API keys (ignored)
├── .gitignore
├── requirements.txt
└── README.md
