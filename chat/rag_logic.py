import os
from google import genai 
from django.conf import settings
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

client = genai.Client(api_key=settings.GOOGLE_API_KEY)

def get_rag_response(query):

    if not query:
        return "Error: No query provided to the RAG system."

    try:

        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        index_path = os.path.join(settings.BASE_DIR, "faiss_index")

        if not os.path.exists(index_path):
            return "Error: FAISS index folder not found. Please run indexing script first."

        vector_db = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)

        docs = vector_db.similarity_search(query, k=3)
        context = "\n".join([d.page_content for d in docs])

        Fallback_Response = "I apologize, but I couldn't find information regarding that in my current knowledge base."

        prompt = f"""
        You are a specialized support assistant. Your goal is to answer questions using ONLY the provided context. 
        
        RULES:

        1. STRICTLY answer using ONLY the provided Context below.

        2. If the Context does not contain the answer, do not use your own knowledge. 

        3. If the answer is missing, respond EXACTLY with this phrase: "{Fallback_Response}"

        4. Do not provide any additional explanations or outside information.

        Context:

        {context}

        User Question: {query}

        """

        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=prompt
        )
        
        return response.text

    except Exception as e:
        return f"RAG Error: {str(e)}"