
import streamlit as st
from rag import index_documents, ask_question
from paperless_api import get_documents

st.set_page_config(
    page_title="AI Document Manager",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Intelligent Document Manager")

st.caption(
    "Powered by Paperless-ngx, Llama 3.2 and RAG"
)

# Sidebar
with st.sidebar:
    st.header("Document Management")

    st.link_button(
        "Open Paperless Document Manager",
        "http://localhost:8000"
    )

    st.subheader("Available Documents")

    try:
        documents = get_documents()

        st.metric("Total Documents", len(documents))

        for doc in documents:
            st.write("📄 " + doc["title"])

    except Exception as e:
        st.error(str(e))

    st.divider()

    if st.button("Index / Refresh Documents"):
        try:
            with st.spinner("Creating document embeddings..."):
                count = index_documents()

            st.session_state.indexed = count > 0
            st.success(f"Indexed {count} text chunks!")

        except Exception as e:
            st.session_state.indexed = False
            st.error(str(e))

    st.divider()
    st.write("LLM: Llama 3.2 3B")
    st.write("Embeddings: Nomic Embed Text")
    st.write("Vector Database: ChromaDB")
    st.write("Architecture: RAG")

# Chat interface
st.subheader("💬 Chat with your Documents")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "indexed" not in st.session_state:
    st.session_state.indexed = False

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input(
    "Ask anything about your documents..."
)

if question:

    if not st.session_state.indexed:
        st.warning(
            "Please click Index / Refresh Documents first."
        )
        st.stop()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching documents and generating answer..."):
                answer, sources = ask_question(question)

            source_links = {
                f"[{s['title']}](http://localhost:8000/documents/{s['document_id']}/details)"
                for s in sources
            }

            result = answer

            if source_links:
                result += "\n\n**Retrieved documents:**\n"
                result += "\n".join(
                    "- " + link for link in sorted(source_links)
                )

            st.markdown(result)

            st.session_state.messages.append({
                "role": "assistant",
                "content": result
            })

        except Exception as e:
            st.error(str(e))
