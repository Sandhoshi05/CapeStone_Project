import streamlit as st

st.title("How to create a session")

inp = st.text_input("Enter your question:")
if st.button("Submit"):
    if inp:
        i = int(inp)
        if 'counter' not in st.session_state:
            st.session_state['counter'] = i
        st.session_state['counter'] = st.session_state['counter'] + 1
        st.write(f"Current counter value: {st.session_state['counter']}")