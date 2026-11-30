import streamlit as st
from generation import generate_answer

st.set_page_config(page_title="Evaluated RAG", page_icon="🤖")
st.title("🤖 Evaluated RAG System")
st.markdown("Ask questions about the **Python Tutorial, Release 3.7.0** document.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is your question?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching document and generating answer..."):
            result = generate_answer(prompt)
            st.markdown(result["answer"])
            
            with st.expander("📚 View Sources"):
                for page in result["sources"]:
                    st.write(f"- Page {page}")

    st.session_state.messages.append({"role": "assistant", "content": result["answer"]})