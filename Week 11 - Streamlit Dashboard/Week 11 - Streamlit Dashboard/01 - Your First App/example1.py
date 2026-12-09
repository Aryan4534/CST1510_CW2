import streamlit as st
import pandas as pd


st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_input, Button, slider usage")
name= st.text_input("Your name: ")

if st.button("Scan Now"):
    st.write("Scanning. . .")

st.slider("Slider", 10, 65, 10, 20)

data = {
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "Score": [85, 92, 78, 90],

}
df= pd.DataFrame(data)
st.dataframe(df)              # interactive, sortable
st.table(df.head(2))            # static, simpler
st.metric("Devices online", 11, delta=-1)


st.success("Number of Students Passed: 3")
st.warning("Number of Students Failed: 1")

slider = st.slider("Age Filter")
st.table(df.loc[df["Age"] > slider])

Name_input= st.text_input("Your name")
st.table(df.loc[df["Name"] == Name_input])
