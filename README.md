# Commercial Insurance Document Extractor 📄🔍

*The core NLP pipeline and entity extraction modules are currently being integrated. The Streamlit frontend is scheduled for deployment shortly.*

## Overview
An end-to-end web application built to automate the ingestion, processing, and data extraction of unstructured commercial insurance PDFs. This tool is designed to achieve transformational efficiencies in operational data capture by bridging the gap between unstructured legal documents and structured analytics.

## The Problem
Insurance underwriting and risk assessment rely heavily on dense, unstructured PDF documents. Manually reviewing these files to extract key policy limits, dates, and clauses is a severe operational bottleneck and prone to human error.

## The Solution
This application leverages modern NLP pipelines and Large Language Models (LLMs) to automatically parse insurance documents, extract critical entities into structured formats, and flag high-risk language deviations.

## Core Features
- **Automated Data Ingestion:** Drag-and-drop interface for uploading commercial insurance PDFs.
- **Intelligent Entity Extraction:** Utilizes LLMs to pull out key data points (Policy Effective Dates, Total Premium, Coverage Limits, Deductibles) into a structured JSON/CSV format.
- **Risk Clause Flagging:** Implements text similarity analysis to compare uploaded clauses against standard baseline templates, automatically highlighting non-standard or altered terms.
- **Side-by-Side Dashboard:** A dual-pane Streamlit UI displaying the original document alongside the extracted, actionable data.

## Proposed Tech Stack
- **Frontend / Dashboard:** Python, Streamlit
- **Document Parsing:** PyMuPDF / pdfplumber
- **NLP & Text Similarity:** `SentenceTransformers`
- **Entity Extraction Engine:** Open-source LLM (e.g., Llama-3 / Mistral) via local inference or API.
