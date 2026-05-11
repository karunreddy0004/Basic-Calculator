from file2 import *
import streamlit as st

n1 = st.number_input("Enter first number")
n2 = st.number_input("Enter second number")

option = st.selectbox(
    "Choose Operation",
    ["Addition", "Multiplication", "Division", "Subtraction"]
)

if st.button("Calculate"):

    if option == "Addition":
        st.write("Result:", add(n1, n2))

    elif option == "Multiplication":
        st.write("Result:", multiply(n1, n2))

    elif option == "Division":
        st.write("Result:", divide(n1, n2))

    elif option == "Subtraction":
        st.write("Result:", subtract(n1, n2))