import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("AI Excel Analyzer")

file = st.file_uploader("Upload Excel File")

if file is not None:
    
    df = pd.read_excel(file)

    st.subheader("Data Preview")
    st.write(df)

    st.subheader("Basic Information")
    st.write(df.describe())

    column = st.selectbox("Select Column For Graph", df.columns)

    fig, ax = plt.subplots()
    df[column].value_counts().plot(kind="bar", ax=ax)

    st.pyplot(fig)

    st.subheader("Total Rows")
    st.write(len(df))