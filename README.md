
# 🤖 RAG Chatbot with LangChain, Azure OpenAI, and Google Gemini

This project is a Retrieval-Augmented Generation (RAG) chatbot built using LangChain, Azure OpenAI embeddings, Chroma vector store, and Google Gemini for response generation. It features a Streamlit-based UI and allows users to ask questions about classic literature such as:

- Alice's Adventures in Wonderland
- The Princess and the Goblin


## 🚀 Features

- Vector store creation using Chroma and Azure OpenAI embeddings
- Document chunking and metadata tagging
- Retrieval of relevant documents using semantic similarity
- Response generation using Google Gemini (Gemini 2.0 Flash)
- Streamlit UI for interactive chatbot experience


🧠 How It Works
creating_vector_store.py: Loads and chunks .txt files, creates embeddings using Azure OpenAI, and stores them in a Chroma vector store.
rag_question.py: Retrieves relevant chunks and generates a response using Google Gemini.
chat_UI.py: Provides a simple Streamlit interface for user interaction.


## 🚀 Setup Instructions
1. **Clone the repository**:
   ```bash
   git clone https://github.com/Vinothini-S-1311/RAG_Chatbot.git
   cd RAG_Chatbot
   ```
2. Install dependencies:
	pip install -r requirements.txt

3. Set up environment variables: Create a .env file in the root directory and add your Google API key:
	AZURE_OPENAI_API_KEY=your_azure_key
   AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
   GOOGLE_API_KEY=your_google_gemini_key

4. Run the Streamlit app:
	streamlit run chat_UI.py
