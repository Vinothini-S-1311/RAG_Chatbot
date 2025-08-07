import streamlit as st
from rag_question import generate_response

st.title("🤖 RAG Chatbot")
st.write("Ask me anything about Alice's adventures in Wonderland! or The princess and the Goblin!")

user_input = st.text_input("Enter a question")


if user_input:
    script = generate_response(user_input)
    st.subheader("Generated Answer:")
    st.write(script)