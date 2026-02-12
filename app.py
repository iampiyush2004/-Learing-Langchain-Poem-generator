import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Gemini LangChain API",
    version="1.0",
    description="A simple API to generate poems and paragraphs using Gemini"
)

# Initialize the Gemini Model
# Using gemini-2.0-flash-lite (as gemini-2.5-flash-lite showed up in your previous model list)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.7
)

# Define Prompts
poem_prompt = ChatPromptTemplate.from_template("write a 2 line smutty poem on {topic}")
para_prompt = ChatPromptTemplate.from_template("write a 2 line para on {topic}")

# LangServe Routes (Optional but good practice for LangChain)
add_routes(
    app,
    poem_prompt | llm,
    path="/poem"
)

add_routes(
    app,
    para_prompt | llm,
    path="/para"
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
