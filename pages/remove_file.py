import streamlit as st
from tauturu_tata.user_settings import UserSettings
from tauturu_tata.text_cleaning import standardize_glottals, remove_diacritics, split_directional_particles
from tauturu_tata.text_file import TextFile

st.write("Remove diacritics from uploaded files (Plain text only)")
with st.form("Submit"):
    files = st.file_uploader("Upload file", type="txt", accept_multiple_files=True)
    settings = UserSettings()
    settings.collocations_widget()
    submit = st.form_submit_button("Submit")

if submit and files:
    with st.status("Running...", expanded=True, type='step'):
        for uploaded_file in files:
            st.write("Reading " + uploaded_file.name + "...")
            file = TextFile(uploaded_file)

            st.write("Remove diacritics...")
            s = file.get_text()
            s = split_directional_particles(s)
            s = standardize_glottals(s)
            s = settings.post_process(s)
            s = remove_diacritics(s)

            st.write("Writing to \"" + file.name + "\"...")
            st.download_button("Download " + file.name, s,
                                key=file.name,
                                file_name=file.name,
                                on_click='ignore')