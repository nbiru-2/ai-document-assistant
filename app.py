import streamlit as st
from main import extract_uploaded_text
from ai import ask_ai

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="wide"
)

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

    document_text = extract_uploaded_text(uploaded_file.getvalue())

    with st.sidebar:
        st.success(f"{uploaded_file.name} is ready")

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

            with st.chat_message("assistant"):
                with st.spinner("Reading your document..."):
                    answer = ask_ai(question, document_text)

                st.write(answer)

else:
    st.info("Upload a PDF from the sidebar to get started.")