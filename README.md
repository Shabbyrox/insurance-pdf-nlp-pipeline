# Commercial Insurance Document Extractor 📄🔍

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![NLP](https://img.shields.io/badge/NLP-HuggingFace-yellow)
![LLM](https://img.shields.io/badge/LLM-Entity_Extraction-brightgreen)

## Overview
An end-to-end web application built to automate the ingestion, processing, and data extraction of unstructured commercial insurance PDFs. This tool is designed to achieve transformational efficiencies in operational data capture by bridging the gap between complex legal documents and structured analytics.

## Business Value
Insurance underwriting and risk assessment rely heavily on dense, unstructured PDF documents. Manually reviewing these files to extract key policy limits, dates, and clauses is a severe operational bottleneck. This application solves that problem by transforming raw document text into actionable, structured data, enabling downstream analytics and faster decision-making.

## Core Features
- **Automated Data Ingestion:** A seamless drag-and-drop interface for uploading single or batched commercial insurance policy PDFs.
- **Intelligent Entity Extraction:** Utilizes advanced Large Language Models (LLMs) to automatically parse unstructured text and pull out key data points, including:
  - Policy Effective & Expiration Dates
  - Total Premiums
  - Coverage Limits & Deductibles
  - Insured Entities
- **Risk Clause Flagging:** Implements NLP text similarity analysis against baseline company templates to automatically flag non-standard, altered, or high-risk language deviations in policy clauses.
- **Side-by-Side Dashboard:** A dual-pane Streamlit UI that displays the original PDF document alongside the extracted, structured data for easy human-in-the-loop verification.
- **Data Export:** Instant export of structured JSON/CSV files to integrate with existing database architectures and analytics pipelines.

## System Architecture
1. **Frontend:** Python & Streamlit 
2. **Document Parsing:** `PyMuPDF` / `pdfplumber` for robust text and table extraction.
3. **NLP & Similarity Engine:** `SentenceTransformers` for calculating cosine similarity on critical legal clauses.
4. **Extraction Engine:** Prompt-engineered LLM pipeline forcing strict JSON outputs for reliable entity mapping.

## Installation

Clone the repository and set up the virtual environment:

```bash
git clone [https://github.com/Shabbyrox/insurance-pdf-nlp-pipeline.git](https://github.com/Shabbyrox/insurance-pdf-nlp-pipeline.git)
cd insurance-pdf-nlp-pipeline
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
