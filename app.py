import streamlit as st
from main import extract_uploaded_pages
from rag import chunk_pages, create_embeddings, ask_with_sources

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="wide"
)


@st.cache_data
def prepare_document(file_bytes):

    pages = extract_uploaded_pages(file_bytes)

    document_text = "\n\n".join(
        f"Page {page['page']}\n{page['text']}"
        for page in pages
    )

    chunks = chunk_pages(pages)

    embeddings = create_embeddings(
        [chunk["text"] for chunk in chunks]
    )

    return document_text, chunks, embeddings


# Sidebar
with st.sidebar:

    st.title("AskHer")
    st.divider()
    st.subheader("📁 Your documents")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    st.divider()
    st.caption("Powered by Qwen and Ollama")
    st.caption("Runs locally on your computer")


# Main interface
st.title("✨ Chat with your document")
st.caption("Less searching. More understanding.")

if uploaded_file is not None:

    with st.spinner("Preparing your document..."):
        document_text, chunks, embeddings = prepare_document(
            uploaded_file.getvalue()
        )

    with st.sidebar:

        st.success(f"{uploaded_file.name} is ready")
        st.caption(f"{len(chunks)} text chunks indexed")

        with st.expander("View document text"):
            st.write(document_text)

    with st.form("question_form"):

        question = st.text_input(
            "Your question",
            placeholder="What would you like to know?"
        )

        submitted = st.form_submit_button(
            "Get answer",
            type="primary"
        )

    if submitted:

        if not question.strip():
            st.warning("Please enter a question.")

        else:

            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant", avatar="✨"):

                with st.spinner("Reading your document..."):
                    answer, sources = ask_with_sources(
                        question, chunks, embeddings
                    )

                st.write(answer)

                with st.expander("📚 Supporting sources"):

                    for chunk, score in sources:

                        st.markdown(f"**Page {chunk['page']}**")
                        st.caption(f"Similarity: {score:.4f}")
                        st.write(chunk["text"])
                        st.divider()

else:
    st.info("Upload a PDF from the sidebar to get started.")