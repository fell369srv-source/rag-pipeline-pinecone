# RAG Pipeline with Pinecone

Production-grade RAG pipeline using Pinecone vector database and LangChain.

## Features

- Document chunking and embedding
- Pinecone vector storage
- Similarity search with metadata filtering
- LangChain integration
- Production monitoring

## Usage

```python
from pipeline import RAGPipeline

pipeline = RAGPipeline(
    pinecone_api_key='your-key',
    model='text-embedding-3-large'
)

pipeline.index_documents('docs/')
result = pipeline.query('What is the company policy?')
```
