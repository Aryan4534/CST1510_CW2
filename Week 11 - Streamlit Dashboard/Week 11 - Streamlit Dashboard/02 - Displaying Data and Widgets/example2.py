
import streamlit as st
import pandas as pd

st.title("Ops Console - Device Dashboard")

df = pd.DataFrame({
    "Device": ["Laptop", "Desktop", "Mobile"],
    "Status": ["Online", "Online", "Offline"],
    "Users": [5, 4, 2]
})

st.subheader("Device Information")

st.dataframe(df)

st.table(df.head(2))

st.metric("Devices Online", 2, delta=1)
