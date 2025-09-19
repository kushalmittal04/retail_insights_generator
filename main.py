from langchain_helper import get_the_agent

import streamlit as st

st.title("AtliQ T Shirts: Database Q&A 👕")

question = st.text_input("Question: ")

if question:
    chain = get_the_agent()
    st.header(f"Answer:")
    st.write("**Fetching the results**")
    response = chain.invoke(question)
    st.write(response)

# Sample Questions
# How many t-shirts do we have left for nike in extra small size and white color?
# How much is the price of the inventory for all small size t-shirts?
# If we have to sell all the Levi’s T-shirts today with discounts applied. How much revenue our store will generate (post discounts)?
# How many white color Levi's t shirts we have available?"
# How many total Levi's tshirts are there in stock in which no discount is applicable?
# How many Levi's tshirts in total are there in stock on which discount is applicable?
