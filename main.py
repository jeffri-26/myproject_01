import streamlit as st
from streamlit_option_menu import option_menu
st.title("my live application")
data=option_menu(
  menu_title="my apps",
  options=["home","about","services"],
) 
