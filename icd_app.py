import pandas as pd
import streamlit as st

# Load ICD-10 data
df = pd.read_csv('icd10.csv')

# Streamlit UI
st.title("🩺 ICD-10 Code Lookup")
st.write("Type an ICD-10 code like **J06.9** to get the condition.")

# Input box
code = st.text_input("Enter ICD-10 Code:")

# If code is entered
if code:
    code = code.strip().upper()
    result = df[df['ICD10_Code'] == code]
    
    if not result.empty:
        condition = result.iloc[0]['Description']
        st.success(f"📝 Condition: {condition}")
    else:
        st.error("❌ ICD-10 code not found. Please try a valid code.")
