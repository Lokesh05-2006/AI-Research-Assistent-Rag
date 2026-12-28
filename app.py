import streamlit as st
from modules.pdf_processing import extract_pdf_text
from modules.text_chunker import create_chunks
from modules.embedding_storage import store_chunks, collection
from modules.search import search_documents

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("AI Research Assistant")

st.header("Upload Research Paper")

uploaded_file = st.file_uploader(
    "Upload Research Paper",
    type=["pdf"]
)

if uploaded_file:
    if st.button("Process PDF"):
        with st.spinner("Processing and storing PDF..."):
            pages = extract_pdf_text(uploaded_file)
            chunks = create_chunks(pages)
            stored_count = store_chunks(chunks, uploaded_file.name)

        st.success("PDF processed and stored successfully!")

        st.write("Total Pages:", len(pages))
        st.write("Total Chunks:", len(chunks))
        st.write("Stored Chunks:", stored_count)

st.divider()

st.header("Ask Questions About Your Research Papers")

query = st.text_input(
    "Enter your research question",
    placeholder="What is the main objective of this research paper?"
)

if st.button("Search Documents"):
    if not query.strip():
        st.warning("Please enter a question.")
    elif collection.count() == 0:
        st.warning("Please upload and process a PDF first.")
    else:
        with st.spinner("Searching research papers..."):
            results = search_documents(query)

        if results:
            st.success(f"Found {len(results)} relevant results!")

            for i, result in enumerate(results, start=1):
                st.subheader(f"Result {i}")
                st.write(result["text"])

                st.caption(
                    f"Source: {result['filename']} | "
                    f"Page: {result['page']}"
                )
        else:
            st.info("No relevant information found.")
