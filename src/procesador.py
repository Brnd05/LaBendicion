import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings # Importación actualizada

def procesar_apuntes(ruta_pdf):
    loader = PyPDFLoader(ruta_pdf)
    paginas = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = text_splitter.split_documents(paginas)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # Aquí es donde estaba el error del pantallazo rojo
    vector_db = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        persist_directory="./vectorstore"
    )
    
    print(f"✅ ¡La Bendición ha leído {len(chunks)} fragmentos!")