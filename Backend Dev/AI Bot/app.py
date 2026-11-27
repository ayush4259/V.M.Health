import streamlit as st
import openai
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate



import os
from dotenv import load_dotenv

load_dotenv()



# Langsmith tracking

os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] ="true"
os.environ["LANGCHAIN_PROJECT"] = "Simple Q&A Chatbot using Groq AI"

# chatprompttemplate
prompts = ChatPromptTemplate.from_messages(
    [
        ("system","You are helpful assistant.Please response according to the user queries"),
        ("user","Question : {question}")

    ]
)


def generate_response(question,api_key,llm,temperature,max_tokens):
    ChatGroq.api_key = api_key
    llm = ChatGroq(model=llm)
    output_parser = StrOutputParser()
    chain = prompts|llm|output_parser
    answer = chain.invoke({'question' : question})
    return answer



# Title of the app
st.title("Enhanced Q&A chatbot with openAI")


# sidebar for settings

st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter your Open AI api key",type ="password")


# dropdown to select varios openai models
llm = st.sidebar.selectbox("Select an OpenAI model",["Llama3-8b-8192","Gemma2-9b-It"])


# Adjust response parameter

temperature =st.sidebar.slider("Temperature" , min_value=0.0,max_value=1.0,value=0.7)
max_tokens =st.sidebar.slider("Max Tokens" , min_value=50,max_value=300,value=150)


# Main interface for user input
st.write("Go ahead and ask any Question")
user_input = st.text_input("You :")


if user_input:
    response = generate_response(user_input,api_key,llm,temperature,max_tokens)
    st.write(response)

else :
    st.write("Please provide the query")