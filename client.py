import requests
import streamlit as st


def get_groq_response(input_lang,input_text):
    json_body={
  "input": {
    "language": input_lang,
    "text": input_text
  },
  "config": {},
  "kwargs": {
    "additionalProp1": {}
  }
}
    response=requests.post("http://127.0.0.1:8000/chain/invoke",json=json_body)

    print(response.json())


    return response.json()

## Streamlit app
st.title("LLM Application Using LCEL")
input_lang=st.text_input("Enter the language to be translated to")
input_text=st.text_input("Enter the text you want to convert to french")

if input_text:
    st.write(get_groq_response(input_lang,input_text)["output"])