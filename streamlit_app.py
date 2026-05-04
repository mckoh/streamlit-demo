import streamlit as st
from functions import *

st.title("Demo Streamlit App")
st.markdown("Hallo und Willkommen in Streamlit. Hier werden App-Träume wahr 😊.")

initialize_database()

name = st.text_input("Name")
description = st.text_input("Beschreibung")
deadline = st.date_input("Datum")

if st.button("submit"):
    add_issue(name=name, description=description, deadline=deadline)

st.write(get_issues())


