import streamlit as st
import requests

st.title("🌾 AgriData AI")

question = st.text_input("Ask a question")

if st.button("Submit"):

    response = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"question": question}
    )

    if response.status_code == 200:
        data = response.json()
        st.success("Answer:")
        st.write(data["answer"])
    else:
        st.error(f"API Error: {response.status_code}")
        st.write(response.text)
