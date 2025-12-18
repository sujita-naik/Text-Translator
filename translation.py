import streamlit as st
from google import genai
client = genai.Client(api_key="AIzaSyBXLYrjEV-0hllxQ3LDR-fSZ2Yr2-ymurU")

st.title("Text Translator")
text = st.text_area("Enter text to translate")
language = st.selectbox(
    "Select language",
    ["Hindi", "Tamil", "Kannada", "Telugu", "Marathi", "Odia", "English"]
)
if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter text to translate.")
    else:
        prompt = f"Translate the following text into{language}:\n\n{text}"

        response = client.models.generate_content(
             model="gemini-2.5-flash",
            contents=prompt
        )

        st.success("Translated Text:")
        st.write(response.text)

