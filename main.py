import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.sidebar.title("Data Input")

uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])
st.sidebar.subheader("Or enter data manually")
data_input = st.sidebar.text_area("Enter data in CSV format (headers included):",
    "Name,Age,Salary\nJohn,28,3000\nAlice,35,4200\nMark,40,5000")


if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    from io import StringIO
    df = pd.read_csv(StringIO(data_input))

st.sidebar.title("Data Filtering")

filter_column = st.sidebar.selectbox("Select column to filter:", df.columns)


unique_values = df[filter_column].unique()
filter_values = st.sidebar.multiselect(f"Select values in {filter_column}:", unique_values, default=unique_values)


filtered_df = df[df[filter_column].isin(filter_values)]


st.title("📊 Data Visualization Dashboard")

st.subheader("Filtered Data Table")
st.dataframe(filtered_df)


st.subheader("Visualization")
numeric_columns = filtered_df.select_dtypes(include=["int64", "float64"]).columns

if len(numeric_columns) > 0:
    column_to_plot = st.selectbox("Select numeric column to plot:", numeric_columns)
    fig, ax = plt.subplots()
    filtered_df[column_to_plot].plot(kind="hist", ax=ax, bins=10, color="skyblue", edgecolor="black")
    ax.set_title(f"Distribution of {column_to_plot}")
    st.pyplot(fig)
else:
    st.warning("No numeric columns available for plotting.")