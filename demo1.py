import streamlit as st
import plotly.express as px 
import pandas as pd
student={
    "Name":["alice","bob","charlie","elina"],
    "Age":[20,21,19,22],
    "City":["New york", "Los angles","Chicago","Houston"],
    "Total":[85,90,78,99]
}
df=pd.DataFrame(student)
st.dataframe(df)
fig=px.bar(df,x="Name",y="Total",color="City", text="Total", title="Student total Marks")
st.plotly_chart(fig)