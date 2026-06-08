import streanlit as st
from streamlit_option_menu import option_menu
st.tittle("my live application")
data=option_menu(
  menu_title="my apps",
  options=["home","about","services"],
) 
