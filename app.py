import pandas as pd
import numpy as np
import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

st.title("🔧 AMC Service RAG Chatbot")

# Load data
df = pd.read_excel("data/amc_service_data.xlsx")

st.write("✅ Data Loaded")

# Convert data to text
df["text"] = df.apply(lambda x: f"{x['Customer']} at {x['Location']} had {x['Fault']} issue in {x['Generator']}. Action taken: {x['Action_Taken']}", axis=1)

documents = df["text"].tolist()

# Load model
st.write("⏳ Loading AI model (first time takes 1-2 min)...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create embeddings
embeddings = model.encode(documents)

# FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# User input
query = st.text_input("Ask your question:")

if query:
    query_embedding = model.encode([query])
    D, I = index.search(np.array(query_embedding), k=3)

    results = [documents[i] for i in I[0]]   # ✅ ADD THIS LINE

    st.subheader("🔍 Results:")
    for r in results:
        st.write(r)

    st.subheader("🤖 Insight:")

if "battery" in query.lower():
    st.write("Battery-related issues are recurring. Recommended to check battery health and replacement schedule.")
elif "overheating" in query.lower():
    st.write("Overheating is a frequent issue. Check coolant levels and radiator condition.")
elif "fuel" in query.lower():
    st.write("Fuel-related issues detected. Inspect fuel lines and leakage points.")
else:
    st.write("Multiple service records found. Analyze patterns and take preventive maintenance actions.")