import streamlit as st
from pypdf import PdfReader
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

# 1. Initialize the Local AI Model (Using Microsoft Phi-3 via Ollama)
llm = Ollama(model="phi3")

# 2. Define the AI's Instructions (The Prompt)
template = """
You are a highly capable analytical assistant. 
Read the following document text and provide a concise, professional summary highlighting the key points.

Document Text:
{text}

Summary:
"""
prompt = PromptTemplate(input_variables=["text"], template=template)

# 3. Build the Web Interface using Streamlit
st.set_page_config(page_title="Local AI Document Analyzer", page_icon="🦙")
st.title("🔒 Secure Local Document Analyzer")
st.markdown("Upload a document to generate a summary. No data leaves your machine.")

# 4. Handle File Uploads
uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

if uploaded_file is not None:
    # Extract text from the PDF
    with st.spinner("Extracting text..."):
        pdf_reader = PdfReader(uploaded_file)
        document_text = ""
        for page in pdf_reader.pages:
            document_text += page.extract_text()
            
    st.success("Text extracted successfully!")
    
    with st.expander("View Raw Text"):
        st.write(document_text[:1000] + "... [Text Truncated]")

    # 5. Process with Local AI
    if st.button("Generate Summary"):
        with st.spinner("AI is analyzing the document (this may take a moment on local hardware)..."):
            formatted_prompt = prompt.format(text=document_text)
            response = llm.invoke(formatted_prompt)
            
            st.subheader("📝 AI Summary")
            st.write(response)