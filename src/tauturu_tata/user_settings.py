import streamlit as st, re

class UserSettings:
    def __init__(self):
        self.amata_char = ""
        self.join_collocations = "None"
    def amata_widget(self):
        self.amata_char = st.radio("Amata character",
                                    options=['ꞌ', 'ʻ', '‘', '\''],
                                    captions=["saltillo/U+A78C", "ʻokina/U+02BB",
                                              "left quote/U+2018", "apostrophe/U+0027 (not recommended)"],
                                    horizontal=True,
                                    help="What character to use for the glottal stop.\n Apostrophes" \
                                    " can be useful where special characters are not accepted," \
                                    "but it can be difficult for computers to figure out later" \
                                    " what is an amata and what is a quote")
    def collocations_widget(self):
        self.join_collocations = st.select_slider("Join collocations",
                                            options=["None", "CIMR Bible style", "All"],
                                            help="e.g. 'atu' + 'ra' = 'atura'.\n" \
                                            " 'All' joins atu, mai, ake, aꞌo, and" \
                                            " iꞌo with ra, na, and nei.\n" \
                                            " 'Bible style' ignores nei")
        
    #for post processing text in accord with user settings
    def post_process(self, text):
        text = self.join_direction_particles(text)
        return self.replace_glottals(text)

    def join_direction_particles(self, text:str) -> str:
        if self.join_collocations == "None":
            return text
        elif self.join_collocations == "All":
            pattern = re.compile(r'\b(mai|atu|ake|iꞌo|aꞌo)\s+(ra|na|nei)\b', re.IGNORECASE)
        else:
            pattern = re.compile(r'\b(mai|atu|ake|iꞌo|aꞌo)\s+(ra|na)\b', re.IGNORECASE)
        return pattern.sub(r'\1\2', text)

    def replace_glottals(self, text:str) -> str:
        return re.sub(r'ꞌ', self.amata_char, text)

    


