import streamlit as st
import requests

st.set_page_config(page_title="POEMPARA Generator", layout="wide")

st.title("✨ Piyush POEMPARA Generator")
st.markdown("Generate short poems and paragraphs using Gemini 2.5 Flash Lite")

# Layout with two columns
col1, col2 = st.columns(2)

with col1:
    st.header("📝 Poem Generator")
    poem_topic = st.text_input("Enter a topic for the poem:", key="poem_input")
    if st.button("Generate Poem"):
        if poem_topic:
            with st.spinner("Writing your poem..."):
                try:
                    # LangServe expects a JSON with "input" key containing the variables
                    response = requests.post(
                        "http://localhost:8000/poem/invoke",
                        json={'input': {'topic': poem_topic}}
                    )
                    if response.status_code == 200:
                        content = response.json()['output']['content']
                        st.success("Here's your poem:")
                        st.write(content)
                    else:
                        st.error(f"Error: {response.status_code}")
                except Exception as e:
                    st.error(f"Failed to connect to API: {str(e)}")
        else:
            st.warning("Please enter a topic.")

with col2:
    st.header("📖 Paragraph Generator")
    para_topic = st.text_input("Enter a topic for the paragraph:", key="para_input")
    if st.button("Generate Paragraph"):
        if para_topic:
            with st.spinner("Writing your paragraph..."):
                try:
                    response = requests.post(
                        "http://localhost:8000/para/invoke",
                        json={'input': {'topic': para_topic}}
                    )
                    if response.status_code == 200:
                        content = response.json()['output']['content']
                        st.success("Here's your paragraph:")
                        st.write(content)
                    else:
                        st.error(f"Error: {response.status_code}")
                except Exception as e:
                    st.error(f"Failed to connect to API: {str(e)}")
        else:
            st.warning("Please enter a topic.")

st.divider()
st.info("Make sure the FastAPI server (app.py) is running on localhost:8000")
