import streamlit as st
from tauturu_tata.byt5_model import ByT5Model

@st.cache_resource
def load_model() -> ByT5Model:
    return ByT5Model('model-onnx')