import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import AzureOpenAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from creating_vector_store import create_vector_store

# Load environment variables from .env
load_dotenv()
create_vector_store()
# Define the persistent directory
current_dir = os.path.dirname(os.path.abspath(__file__))
persistent_directory = os.path.join(
    current_dir, "db", "chroma_db_with_metadata")

# Define the embedding model
embeddings = AzureOpenAIEmbeddings(
        model="text-embedding-ada-002"
    )  

# Load the existing vector store with the embedding function
db = Chroma(persist_directory=persistent_directory,
            embedding_function=embeddings)

# Retrieve relevant documents based on the query
def retrieve_relevant_documents(query):
    """Retrieve relevant documents based on the user's query."""
    retriever = db.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 3},
    )
    return retriever.invoke(query)

# # Display the relevant results with metadata
# print("\n--- Relevant Documents ---")
# for i, doc in enumerate(relevant_docs, 1):
#     print(f"Document {i}:\n{doc.page_content}\n")

def generate_response(query):
    relevant_docs = retrieve_relevant_documents(query)
    # Combine the query and the relevant document contents
    combined_input = (
        "Here are some documents that might help answer the question: "
        + query
        + "\n\nRelevant Documents:\n"
        + "\n\n".join([doc.page_content for doc in relevant_docs])
        + "\n\nPlease provide a rough answer based only on the provided documents. If the answer is not found in the documents, respond with 'I'm not sure'. Don't say based on the documents, just provide the answer directly."
    )

    # Create a Chat model
    model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

    # Define the messages for the model
    messages = [
        SystemMessage(content="You are a helpful assistant."),
        HumanMessage(content=combined_input),
    ]

    # Invoke the model with the combined input
    result = model.invoke(messages)

    return result.content
