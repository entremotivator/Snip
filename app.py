import streamlit as st
import pandas as pd

st.title("My Streamlit App")
st.write("This is some regular text.")

# Load CSV file
csv_file = "html_snippets.csv"  # replace with your CSV file path
df = pd.read_csv(csv_file)

# Assuming CSV has columns: "name" and "html_code"
st.sidebar.title("Select HTML snippet")
snippet_name = st.sidebar.selectbox("Choose a snippet", df["name"])

# Get the selected HTML code
selected_html = df.loc[df["name"] == snippet_name, "html_code"].values[0]

# Display HTML
st.markdown(selected_html, unsafe_allow_html=True)
