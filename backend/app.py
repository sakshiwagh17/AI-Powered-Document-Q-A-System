from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import os
import shutil

from loaders.document_loader import load_text_file, load_pdf_folder
from chunking.text_splitter import chunk_documents
from embeddings.embedding_manager import EmbeddingManager
from vectordb.chroma_store import ChromaVectorStore
from rag.rag_pipeline import RAGPipeline
from rag.llm import generate_answer

app = FastAPI(title="AI Document Q&A System")

UPLOAD_DIR = "./data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

embedder = EmbeddingManager()
vector_store = ChromaVectorStore()
rag = RAGPipeline()

# ---------- MODELS ----------
class QuestionRequest(BaseModel):
    question: str

# ---------- ROUTES ----------

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Load document
    if file.filename.endswith(".pdf"):
        docs = load_pdf_folder(UPLOAD_DIR)
    else:
        docs = load_text_file(file_path)

    # Chunk
    chunks = chunk_documents(docs)
    texts = [c.page_content for c in chunks]
    metadatas = [c.metadata for c in chunks]

    # Embed + store
    embeddings = embedder.embed_texts(texts)
    vector_store.add_documents(texts, embeddings, metadatas)

    return {"message": "Document uploaded and indexed successfully"}

@app.post("/ask")
async def ask_question(payload: QuestionRequest):
    context = rag.retrieve_context(payload.question)
    answer = generate_answer(context, payload.question)

    return {
        "question": payload.question,
        "answer": answer
    }
