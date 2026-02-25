from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") 


model_name = ChatGoogleGenerativeAI(model="gemini-1.5-flash",api_key=gemini_api_key )
st.header("reasearch tool")
topic_input=st.selectbox("select reasearch paper",["the development of genai","relevance of ml","importance of python"])
style_input=st.selectbox("select style",["begineer" ,"technical" ,"coding-heavy"])
length_input=st.selectbox("select length",["one paragraph","2-3 paragraph" ,"10 paragraph"])
template=ChatPromptTemplate(messages=[("human","""summarise title {topic_input} with length {length_input} with style {style_input}
                            it should be concise if u do not havr neought information do not try to try say i don not have info about this)
    """)],
    input_variables=["topic_input","style_input","length_input"])
prompt=template.invoke({
    "topic_input":topic_input,
    "style_input":style_input,
    "length_input":length_input
})
if(st.button('summarize')):
    result=model_name.invoke(prompt)
    st.write(result.content)

   



