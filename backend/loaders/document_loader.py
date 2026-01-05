from langchain_community.document_loaders import TextLoader, PyMuPDFLoader
import os

def load_text_file(path: str):
    loader = TextLoader(path, encoding="utf-8")
    return loader.load()

def load_pdf_folder(folder_path: str):
    documents = []
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            loader = PyMuPDFLoader(os.path.join(folder_path, file))
            documents.extend(loader.load())
    return documents
