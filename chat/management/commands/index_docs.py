from django.core.management.base import BaseCommand
from django.conf import settings  
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os

class Command(BaseCommand):
    help = "Loads a PDF and creates a local FAISS index for the RAG chatbot."

    def handle(self, *args, **options):
        self.stdout.write("Starting document ingestion...")

        pdf_path = os.path.join(settings.BASE_DIR, "data", "big-o-cheatsheet.pdf")
        
        if not os.path.exists(pdf_path):
            self.stdout.write(self.style.ERROR(f"File not found at: {pdf_path}"))
            self.stdout.write(self.style.WARNING("Ensure you have a folder named 'data' in your project root with the PDF inside."))
            return

        loader = PyPDFLoader(pdf_path)
        data = loader.load()

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        docs = text_splitter.split_documents(data)


        self.stdout.write(f"Generating embeddings for {len(docs)} chunks...")
        #embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        vector_db = FAISS.from_documents(docs, embeddings)
        
        index_save_path = os.path.join(settings.BASE_DIR, "faiss_index")
        vector_db.save_local(index_save_path)
        
        self.stdout.write(self.style.SUCCESS(f"FAISS index created successfully at: {index_save_path}"))