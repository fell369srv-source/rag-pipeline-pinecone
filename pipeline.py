import pinecone
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Pinecone

class RAGPipeline:
    def __init__(self, pinecone_api_key: str, model: str = 'text-embedding-3-large'):
        self.pinecone = pinecone.Pinecone(api_key=pinecone_api_key)
        self.embeddings = OpenAIEmbeddings(model=model)
        self.index = None
        
    def index_documents(self, path: str):
        # Load and split documents
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        # Create embeddings and store in Pinecone
        self.index = Pinecone.from_documents(documents, self.embeddings)
        
    def query(self, query: str, top_k: int = 5):
        results = self.index.similarity_search(query, top_k=top_k)
        return [doc.page_content for doc in results]
