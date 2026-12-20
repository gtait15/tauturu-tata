# tauturu-tata
This is the repository for the Tauturu tātā (spelling support) tool for Māori ʻAvaiki Nui (Cook Islands Māori).

Install the necessary dependencies:
```
pip install -r requirements.txt
```

Run the streamlit app:
```
streamlit run app.py
```
The app allows users to enter text through a textbox or file upload. The 'predict'
option attempts to convert text into the spelling system used for the Cook Islands Māori Revised (CIMR) New Testament. It uses a fine-tuned ByT5 model to normalize 
macrons (long vowels) and apostrophe-like characters (glottal stops).


