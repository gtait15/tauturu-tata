import streamlit as st
from tauturu_tata.text_cleaning import remove_diacritics, standardize_glottals, split_directional_particles
from tauturu_tata.user_settings import UserSettings
#
with st.form("Submit"):
    msg = st.text_area("Enter text")
    settings = UserSettings()
    settings.collocations_widget()
    submit = st.form_submit_button("Submit")
if submit:
    with st.status("Running...", expanded=True):
        msg = standardize_glottals(msg)
        msg = split_directional_particles(msg)
        msg = settings.post_process(msg)
        msg = remove_diacritics(msg)
        st.write(msg)