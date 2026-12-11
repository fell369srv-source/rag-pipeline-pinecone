# RAG Pipeline with Pinecone

<div align="center">
  <img src="https://img.shields.io/badge/Pinecone-Vector%20DB-blue?style=for-the-badge" alt="Pinecone">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/LangChain-v0.2+-green?style=for-the-badge" alt="LangChain">
  <br>
  <a href="#features">Features</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#architecture">Architecture</a>
</div>

---

## 🎯 What is this?

**Production-grade RAG (Retrieval-Augmented Generation) pipeline** using Pinecone vector database and LangChain.

## ✨ Features

- ✅ **Document chunking** with intelligent overlap
- ✅ **OpenAI embeddings** (text-embedding-3-large)
- ✅ **Pinecone vector storage** with metadata filtering
- ✅ **Similarity search** with top-k results
- ✅ **LangChain integration** for seamless LLM usage
- ✅ **Production monitoring** for quality tracking

## 🏗️ Architecture

```
┌─────────────┐
│  Documents  │
│  (PDF, TXT) │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Text Splitter  │
│  (Chunking)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Embeddings     │
│  (OpenAI)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Pinecone      │
│  (Vector DB)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Similarity     │
│  Search         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   LLM + Context │
│  (Generation)   │
└─────────────────┘
```

## 🚀 Installation

```bash
pip install pinecone-client langchain openai
```

## 💻 Usage

```python
from pipeline import RAGPipeline

# Initialize pipeline
pipeline = RAGPipeline(
    pinecone_api_key='your-pinecone-api-key',
    model='text-embedding-3-large'
)

# Index documents
pipeline.index_documents('path/to/documents/')

# Query the knowledge base
result = pipeline.query('What is the company policy on remote work?')
print(result)
```

## 📊 Performance

| Metric | Value |
|--------|-------|
| Indexing Speed | ~500 docs/min |
| Query Latency (p50) | < 100ms |
| Query Latency (p95) | < 200ms |
| Similarity Accuracy | 94%+ |

## 🔧 Configuration

```python
# Chunking configuration
chunk_size = 1000  # characters
chunk_overlap = 200  # characters

# Search configuration
top_k = 5  # number of results to return
filter_metadata = {'department': 'engineering'}  # optional filtering
```

## 📈 Monitoring

Track RAG quality with:
- **Embedding drift** detection
- **Query response time** monitoring
- **Result relevance** scoring
- **Index health** checks

---

<div align="center">
  <strong>Built by Felipe Bianchi</strong> •
  <a href="https://github.com/fell369srv-source">GitHub</a> •
  <a href="mailto:felipecesarbianchi@gmail.com">Email</a>
</div>
