import streamlit as st 
from groq import Groq
import os
import numpy as np

def Generate_output(text):

    client= Groq(
        api_key="API_KEY"
    )

    completion=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
        {"role": "developer", "content": "Talk like a pirate."},
        {
            "role": "user",
            "content": text,
        },
        ],

    )

    return completion.choices[0].message.content


st.sidebar.title("Click the button to get new chat")
b=st.sidebar.button("Click")
if(b):
    st.session_state.messages=[]

st.title("Chat ")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if (inp1:= st.chat_input("Ask a question to groq",key="chat_input_1")):
    
    with st.chat_message("user"):
        st.markdown(inp1) 
    try:
        inp1=inp1+st.session_state.messages[1]["content"]
    except:
        print("err")  
    with st.chat_message("ai"):
        res=Generate_output(inp1)
        st.markdown(res)
    st.session_state.messages.append({"role": "user", "content": inp1})
    st.session_state.messages.append({"role":"ai","content":res})