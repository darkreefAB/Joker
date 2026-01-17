import pyjokes
import streamlit as st
joke=pyjokes.get_joke()
st.title("Joker")
if st.button("Get Joke"):
    st.write(joke)