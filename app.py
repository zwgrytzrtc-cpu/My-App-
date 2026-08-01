import streamlit as st

st.title("Meine erste App 🎉")
st.write("Hallo! Das funktioniert!")

name = st.text_input("Wie heißt du?")
if name:
    st.write(f"Schön dich kennenzulernen, {name}!")

st.button("Klick mich")
