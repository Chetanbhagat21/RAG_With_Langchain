
import streamlit as st

from src.rag.data_loader import load_all_documents
from src.rag.vectorstore import FaissVectorStore
from src.rag.search import RAGSearch


st.set_page_config(
    page_title="RAG with LangChain",
    page_icon="📚",
    layout="wide"
)


@st.cache_resource
def load_rag_pipeline():
    docs = load_all_documents("data")

    store = FaissVectorStore("faiss_store")
    store.load()

    rag_search = RAGSearch()

    return rag_search


st.title("RAG with LangChain")
st.write("Ask questions about your documents and get AI-generated answers.")

query = st.text_input(
    "Enter your question",
    placeholder="What is cold email generation?"
)

if st.button("Generate Answer", type="primary"):
    if query.strip():
        try:
            with st.spinner("Searching documents and generating your answer..."):
                rag_search = load_rag_pipeline()
                answer = rag_search.search_and_summarize(
                    query,
                    top_k=3
                )

            st.subheader("Generated Answer")
            st.markdown(answer)

        except Exception as e:
            st.error(f"An error occurred: {e}")

    else:
        st.warning("Please enter a question first.")
