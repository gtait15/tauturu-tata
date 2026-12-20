import streamlit as st
from tauturu_tata.byt5_model import ByT5Model
from tauturu_tata.user_settings import UserSettings
from tauturu_tata.text_file import TextFile

@st.cache_data
def load_model() -> ByT5Model:
    return ByT5Model('models/byt5-small')

st.write("Predict diacritics from uploaded files (Plain text only)")
with st.form("Submit"):
    files = st.file_uploader("Upload file", type="txt", accept_multiple_files=True)
    settings = UserSettings()
    settings.amata_widget()
    settings.collocations_widget()
    submit = st.form_submit_button("Submit")
if submit and files:
    with st.status("Running...", expanded=True, type='step'):
        st.write("Loading model...")
        model = load_model()
        for uploaded_file in files:
            st.write("Reading " + uploaded_file.name + "...")
            file = TextFile(uploaded_file)

            st.write("Predicting...")
            file.lines = model.list_infer(file.lines)
            s = settings.post_process(file.get_text())

            st.write("Writing to \"" + file.name + "\"...")
            st.download_button("Download " + file.name, s,
                                key=file.name,
                                file_name=file.name,
                                on_click='ignore')