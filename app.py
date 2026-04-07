import streamlit as st
import fitz  # PyMuPDF
import pandas as pd
import ollama
import json

# --- UI Configuration ---
st.set_page_config(page_title="Insurance PDF Extractor", page_icon="📄", layout="wide")

# --- AI Extraction Logic ---
def extract_entities_with_ai(text):
    """Uses local Llama-3 to extract specific insurance entities."""
    prompt = f"""
    Extract the following entities from the insurance text provided below:
    1. Policy Effective Date
    2. Total Premium (include currency)
    3. Liability Limit
    4. Insured Name

    Return the data ONLY as a valid JSON object with these keys: 
    "effective_date", "total_premium", "liability_limit", "insured_name".
    If a value is not found, use "Not Found".

    Text:
    {text[:4000]} # Limiting text length for the model context
    """
    
    response = ollama.chat(model='llama3', messages=[
        {'role': 'user', 'content': prompt}
    ])
    
    # Clean and parse JSON from the response
    try:
        return json.loads(response['message']['content'])
    except:
        st.error("AI failed to return valid JSON. Here is the raw response:")
        st.write(response['message']['content'])
        return None

def extract_text_from_pdf(pdf_file):
    text = ""
    with fitz.open(stream=pdf_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text("text") + "\n\n"
    return text

# --- UI Layout ---
st.title("📄 Commercial Insurance Document Extractor")
st.markdown("Powered by Local Llama-3 Inference")
st.divider()

uploaded_file = st.file_uploader("Upload a Commercial Insurance PDF", type=["pdf"])

if uploaded_file is not None:
    left_col, right_col = st.columns(2)
    
    with st.spinner("Step 1: Extracting text..."):
        extracted_text = extract_text_from_pdf(uploaded_file)
    
    with left_col:
        st.subheader("Raw Document Text")
        st.text_area("Extracted Text", extracted_text, height=500)
        
    with right_col:
        st.subheader("AI Analysis Results")
        if st.button("Run AI Extraction"):
            with st.spinner("Step 2: Llama-3 is analyzing the document..."):
                entities = extract_entities_with_ai(extracted_text)
                
                if entities:
                    # Convert JSON to a clean list for the table
                    table_data = {
                        "Entity": ["Insured Name", "Effective Date", "Total Premium", "Liability Limit"],
                        "Value": [
                            entities.get("insured_name"),
                            entities.get("effective_date"),
                            entities.get("total_premium"),
                            entities.get("liability_limit")
                        ]
                    }
                    st.success("Extraction Complete!")
                    st.table(pd.DataFrame(table_data))
                    
                    # Bonus: Download as JSON
                    st.download_button(
                        label="Download as JSON",
                        data=json.dumps(entities, indent=4),
                        file_name="extracted_policy_data.json",
                        mime="application/json"
                    )
else:
    st.info("Please upload a PDF document to begin.")