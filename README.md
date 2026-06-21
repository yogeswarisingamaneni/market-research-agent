---
title: Market Research Agent
emoji: 📈
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.45.1
app_file: app.py
pinned: false
---

# AI Market Research Agent with RAG

## Overview

This project is an AI-powered Market Research Agent that performs real-time web research using SerpAPI and generates professional market research reports using the Qwen 2.5 7B Instruct model.

The project also includes a Retrieval Augmented Generation (RAG) system using Sentence Transformers and FAISS for semantic search over stored knowledge.

## Features

* Real-time market research
* Competitor analysis
* Market trend analysis
* Opportunity identification
* PDF report generation
* Semantic search using embeddings
* FAISS vector database
* RAG-based question answering

## Technologies Used

* Python
* Hugging Face Inference API
* Qwen 2.5 7B Instruct
* SerpAPI
* Sentence Transformers
* FAISS
* ReportLab
* LangChain

## Project Structure

* chatbot.py
* search.py
* research_agent.py
* rag_test.py
* knowledge.txt

## How to Run

1. Create a virtual environment
2. Install dependencies

pip install -r requirements.txt

3. Create a .env file

HF_TOKEN=your_huggingface_token

SERPAPI_API_KEY=your_serpapi_key

4. Run the Market Research Agent

python research_agent.py

5. Run the RAG System

python rag_test.py

## Future Improvements

* Streamlit UI
* Multi-company comparison
* Persistent vector database
* LangChain agents
* Chat with generated reports
