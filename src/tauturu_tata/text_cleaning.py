import re
import textwrap

def contains_language(line: str) -> bool:
    # look for any alpha character or vowel with diacritics
    if not re.search(r"[a-zA-ZāēīōūĀĒĪŌŪ]", line):
        return False
    return True

def remove_extra_whitespace(line: str) -> str:
    return re.sub(r"[\s\u200B\u200C\u200D\u2060\uFEFF]+", " ", line).strip()

def standardize_line_breaks(text: str, max_chars=256) -> str:
    # add one \n character after each sentence
    text = re.sub(r"([.!?])\s*", r"\1\n", text)
    text = re.sub(r'([.!?])\n"\s*', r'\1"\n', text)
    text = re.sub(r"@", r"\n", text)

    # split lines that are too long
    new_text = ""
    for line in text.split("\n"):
        #skip blank lines
        if not remove_extra_whitespace(line):
            continue
        if len(line) > max_chars:
            # try to split at commas first
            vals = line.split(",")
            for i, val in enumerate(vals):
                # restore removed commas (every piece except the last had one)
                if i < len(vals) - 1:
                    val += ","
                # drop the space left after the comma, and skip pieces with no text
                val = val.strip()
                if not val.strip(","):
                    continue
                # if still too long, split at max length
                if len(val) > max_chars:
                    new_text += textwrap.fill(val, width=max_chars, break_on_hyphens=False) + "\n"
                else:
                    new_text += val + "\n"
        else:
            new_text += line + "\n"
    return new_text


def remove_diacritics(text: str) -> str:
    text = re.sub(r"ā", "a", text)
    text = re.sub(r"ī", "i", text)
    text = re.sub(r"ē", "e", text)
    text = re.sub(r"ō", "o", text)
    text = re.sub(r"ū", "u", text)
    text = re.sub(r"Ā", "A", text)
    text = re.sub(r"Ī", "I", text)
    text = re.sub(r"Ē", "E", text)
    text = re.sub(r"Ō", "O", text)
    text = re.sub(r"Ū", "U", text)
    text = re.sub(r"ꞌ", "", text)
    text = re.sub(r"\u0304", "", text)
    return text

def split_directional_particles(text: str) -> str:
    pattern = re.compile(r'\b(mai|atu|ake|iꞌo|aꞌo)(ra|na|nei)\b', re.IGNORECASE)
    text = pattern.sub(r'\1 \2', text)
    return text

# adapted from Rolando Coto-Solano's code https://colab.research.google.com/drive/1DaZQLExhN3B2O0jiDXkoT69DGIFZYjjw
def standardize_glottals(line: str, change_straight_quote: bool = True) -> str:

    output = line
    standard_glottal = "ꞌ"

    weird_apostrophes = [
        "’",  # RIGHT SINGLE QUOTATION MARK (U+2019) – the preferred typographic apostrophe in English.
        "‘",  # LEFT SINGLE QUOTATION MARK (U+2018) – opening single quote; sometimes misused as an apostrophe.
        "‛",  # SINGLE HIGH-REVERSED-9 QUOTATION MARK (U+201B) – opening form in some styles.
        "＇",  # FULLWIDTH APOSTROPHE (U+FF07) – for fullwidth/monospaced CJK contexts
        "❛",  # HEAVY SINGLE TURNED COMMA QUOTATION MARK ORNAMENT (U+275B).
        "❜",  # HEAVY SINGLE COMMA QUOTATION MARK ORNAMENT (U+275C).
        "ʼ",  # MODIFIER LETTER APOSTROPHE (U+02BC) – used in many languages (e.g., Ukrainian, Uzbek) and in IPA.
        "ʻ",  # MODIFIER LETTER TURNED COMMA (U+02BB) – Hawaiian ʻokina, Samoan, etc.
        "ʽ",  # MODIFIER LETTER REVERSED COMMA (U+02BD) – used in some transliteration systems.
        "ʾ",  # MODIFIER LETTER RIGHT HALF RING (U+02BE) – transliteration of Arabic hamza.
        "ʿ",  # MODIFIER LETTER LEFT HALF RING (U+02BF) – transliteration of Arabic ʿayn.
        "Ꞌ",  # LATIN CAPITAL LETTER SALTILLO (U+A78B).
        "ꞌ",  # SALTILLO
        "′",  # PRIME (U+2032) – minutes/feet/arcminutes; often confused with apostrophe.
        "‵",  # REVERSED PRIME (U+2035).
        "ʹ",  # MODIFIER LETTER PRIME (U+02B9).
        "´",  # ACUTE ACCENT (U+00B4).
        "`",  # GRAVE ACCENT (U+0060).
        "ˊ",  # MODIFIER LETTER ACUTE ACCENT (U+02CA).
        "ˋ",  # MODIFIER LETTER GRAVE ACCENT (U+02CB).
        "ˈ",  # MODIFIER LETTER VERTICAL LINE (U+02C8) – primary stress mark in IPA.
        "᾽",  # GREEK KORONIS (U+1FBD) – elision mark (apostrophe-like).
        "᾿",  # GREEK PSILI (U+1FBF) – smooth breathing.
        "῾",  # GREEK DASIA (U+1FFE) – rough breathing.
        "´",  # GREEK OXIA (U+1FFD) – acute-like.
        "΄",  # GREEK TONOS (U+0384).
        "`",  # GREEK VARIA (U+1FEF) – grave-like.
        "՚",  # ARMENIAN APOSTROPHE (U+055A).
        "׳",  # HEBREW PUNCTUATION GERESH (U+05F3).
        "ߴ",  # NKO HIGH TONE APOSTROPHE (U+07F4).
        "ߵ",  # NKO LOW TONE APOSTROPHE (U+07F5).
    ]
    if change_straight_quote:
        weird_apostrophes.append(
            "'"
        )  # APOSTROPHE (U+0027) – ASCII straight quote; also used for feet/minutes in ASCII.)
    for c in weird_apostrophes:
        output = output.replace(c, standard_glottal)

    return output
