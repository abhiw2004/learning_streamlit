import streamlit as st
import pandas as pd
st.title("Streamlit text input")

name = st.text_input("Enter your name : ")
age = st.slider("Select your age", 0,100,25)
options = ["Java","C++","Pythn","Javascript"]
choice = st.selectbox("Choose your language : ",options)
if name : 
    st.write(f"Hello, {name}")
    st.write(f"Your age is {age}")
    st.write(f"You are studying the language {choice}")

df = pd.DataFrame({
    'name' : ["Amar","Akbar","Anthony"],
    'age' : [23,24,26],
    'city' : ["Delhi","Bangalore","Mumbai"]
})
df.to_csv("sampledata.csv")
st.write(df)

uploaded_file = st.file_uploader("Choose a csv file",type='csv')
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)