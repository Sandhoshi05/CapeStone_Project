import streamlit as st
st.title("Session Management Example")

inp = st.text_input("Enter some text:", key="input_text")
i = int(inp)
if st.button("Submit"):
    i += 1
    st.write(f"Entered value: {inp}  Processed value: {i}")
    