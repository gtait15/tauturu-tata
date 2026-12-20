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
The app allows users to enter text through a textbox or file upload. The 'predict' option attempts to convert text into the spelling system used for the Cook Islands Māori Revised (CIMR) New Testament. It uses a fine-tuned ByT5 model to normalize macrons (long vowels) and apostrophe-like characters (glottal stops).


The diacritic restoration model is licensed under the conditions of the ꞌĀkonoꞌanga License, a Māori ꞋAvaiki Localisation of the Kaitiaki License: Kaitiakitanga; Rōpū Māori Data Sovereignty License 1.1 (https://github.com/TeHikuMedia/Kaitiakitanga-License), created by Te Hiku Media. Please read the file LICENSE.md for more details. You can use the model for non-profit purposes, but you must contact the authors to reuse it. Unless you are a member of the Cook Islands Māori community, please do not attempt to take the data from the model.