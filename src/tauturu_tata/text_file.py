from streamlit.typing import UploadedFile
from io import StringIO

class TextFile:
    def __init__(self, file: UploadedFile):
        self.name = self.generate_file_name(file.name)
        self.lines = StringIO(file.getvalue().decode("utf-8")).readlines()

    def generate_file_name(self, orig_name: str):
        name_parts = orig_name.split(".")
        #if uploaded file doesnt have file extension
        if len(name_parts) < 2:
            name = name_parts[0] + "_corrected"
        #put _corrected before file extension
        else:
            name_parts[-2] = name_parts[-2] + "_corrected"
            name_parts[-1] = "." + name_parts[-1]
            name = ""
            for name_part in name_parts:
                name += name_part
        return name
    
    def get_text(self):
        s = ""
        for line in self.lines:
            s += line
        return s.strip()