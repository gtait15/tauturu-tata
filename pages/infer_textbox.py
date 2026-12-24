import streamlit as st

from tauturu_tata.user_settings import UserSettings
from tauturu_tata.caches import load_model

st.write("Predict diacritics from entered text")
with st.form("Submit"):
    msg = st.text_area("Enter text")
    settings = UserSettings()
    settings.amata_widget()
    settings.collocations_widget()
    submit = st.form_submit_button("Submit")
if submit:
    with st.status("Running...", expanded=True, type='step'):
        st.write("Loading model...")
        model = load_model()
        st.write("Predicting...")
        prediction = model.plain_text_infer(msg)
        prediction = settings.post_process(prediction)
    st.write(prediction)
