# Privacy-First AI Document Analyzer

## Overview
An enterprise-ready, locally hosted AI web application designed to analyze and summarize highly sensitive documents. This tool guarantees **Zero Data Leakage** by executing all Large Language Model (LLM) operations strictly on local hardware, completely air-gapped from public APIs like OpenAI.

## Tools Used
- **AI Engine:** Ollama (running Microsoft's highly efficient Phi-3 model)
- **Application Framework:** Python & Streamlit
- **Orchestration:** LangChain & PyPDF

## The Value Proposition
As organizations face stricter data privacy regulations (GDPR, HIPAA, and internal ISMS policies), uploading proprietary documents to public AI models poses a massive security risk. This application solves that problem by bringing the AI directly to the data, ensuring that sensitive corporate intellectual property never leaves the internal network.

## How to Run Locally
1. Install [Ollama](https://ollama.com/) and run `ollama run phi3` in your terminal.
2. Clone this repository and create a virtual environment (`python -m venv venv`).
3. Activate the environment and install dependencies: `pip install streamlit langchain langchain-core pypdf`.
4. Launch the application: `streamlit run app.py`.