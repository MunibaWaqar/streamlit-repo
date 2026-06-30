import streamlit as st
import pandas as pd
import streamlit as st

from numpy.random import default_rng as rng
st.write("This is some text.")


with st.sidebar:
    st.header("About App")
    st.write("this is my first app")

    
st.header('this is diver header', divider='rainbow')

st.markdown('This is a markdown')
col1, col2 =st.columns(2)
with col1:
    x= st.slider("choose an x value", 1, 10)
with col2:
   st.write("the value of :blue[***x***] is ", x)

   df = pd.DataFrame(rng(0).standard_normal((20, 3)), columns=["a", "b", "c"])

st.area_chart(df)
