import chromadb
from chromadb.config import Settings

class ChromaVectorStore:
    def __init__(self, persist_dir="./chroma_db"):
        self.client = chromadb.Client(
            Settings(persist_directory=persist_dir)
        )
        self.collection = self.client.get_or_create_collection("documents")

    def add_documents(self, texts, embeddings, metadatas):
        ids = [str(i) for i in range(len(texts))]
        self.collection.add(
            documents=texts,
            embeddings=embeddings.tolist(),
            metadatas=metadatas,
            ids=ids
        )

    def search(self, query_embedding, k=4):
        return self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=k
        )
