from embeddings.embedding_manager import EmbeddingManager
from vectordb.chroma_store import ChromaVectorStore

class RAGPipeline:
    def __init__(self):
        self.embedder = EmbeddingManager()
        self.vector_store = ChromaVectorStore()

    def retrieve_context(self, query: str, top_k=4) -> str:
        query_embedding = self.embedder.embed_query(query)
        results = self.vector_store.search(query_embedding, k=top_k)
        documents = results["documents"][0]
        return "\n\n".join(documents)
