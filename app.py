import streamlit as st

pg = st.navigation(
    [st.Page("pages/infer_textbox.py", title='Predict (Text Entry)'),
     st.Page("pages/infer_file.py", title="Predict (File Upload)"),
      st.Page("pages/remove_textbox.py", title='Remove (Text Entry)'),
      st.Page("pages/remove_file.py", title="Remove (File Upload)"),
      st.Page("pages/about.py", title="About")],
                   position='top', expanded=True)
pg.run()
