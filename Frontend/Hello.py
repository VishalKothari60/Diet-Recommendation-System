import streamlit as st

st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)

st.write("# Welcome to Diet Recommendation System! 👋")
st.markdown(
    """
    <style>
    .stApp {
        background-color: #e6f7ff;  /* Change this to any color you like */
    }
    </style>
    """,
    unsafe_allow_html=True
)



st.sidebar.success("Select a recommendation app.")