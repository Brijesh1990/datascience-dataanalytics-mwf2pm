# used streamlit
# how to run streamlite run dashboard1.py
import streamlit as st 
# application dashboard titles 
st.title("Sales Dashbaroad")
# application text display
st.write("Welcome to Sales Analysis Dashboard")
# display heading 
st.header("Sales Dashboard Analysis")
# Display information 
st.success("Application successfully started")
# display a Numbers 
st.metric(
    label="Total Sales", 
    value="₹ 5000000", 
    delta="10%"
)


