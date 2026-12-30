import streamlit as st
from main import extract_uploaded_text
from ai import ask_ai

st.title("AI Document Assistant")
st.write("Upload a PDF and ask questions.")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:

    st.success("File uploaded successfully!")

    document_text = extract_uploaded_text(uploaded_file.getvalue())

    with st.expander("View extracted text"):
        st.write(document_text)

    question = st.text_input("Ask a question")

    if st.button("Get answer"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            with st.spinner("Generating answer..."):
                answer = ask_ai(question, document_text)

            st.subheader("Answer")
            st.write(answer)