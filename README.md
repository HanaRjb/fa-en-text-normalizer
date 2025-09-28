# Text Normalizers

This repository contains two Python modules for robust text normalization in **Persian** and **English**, designed to clean, standardize, and prepare text for NLP or data processing tasks.

---

## 🌟 Features Comparison

| Feature                             | Persian Normalizer (`Fa_text_normalizer`)                   | English Normalizer (`En_text_normalizer`)                     |
| ----------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------- |
| **Fix Encoding & Smart Characters** | ✔ Fixes Arabic characters to Persian (`ك` → `ک`)            | ✔ Fixes encoding issues, smart quotes, and punctuation        |
| **Numbers**                         | ✔ Converts Persian numbers to English (`۱۲۳` → `123`)       | ✔ Normalizes numbers in text                                  |
| **HTML & Control Characters**       | ✔ Strips HTML and removes invisible/control chars           | ✔ Strips HTML and removes invisible/control chars             |
| **Emails & URLs**                   | ✔ Preserved intact                                          | ✔ Option to keep, mask, or remove                             |
| **Embedded Numbers in Words**       | ✔ Corrects words like `fa13ke` → `fake`                     | ✔ Removes digits attached to letters (`random123` → `random`) |
| **Letter Elongation**               | ✔ Reduces excessive repeated letters (`عاااالییی` → `عالی`) | ✔ Reduces repeated letters (`sooo` → `so`)                    |
| **Whitespace & Half-Spaces**        | ✔ Normalizes spaces and preserves zero-width non-joiner     | ✔ Cleans extra spaces and line breaks                         |
| **Aggressive Mode**                 | ✖ (single cleaning mode)                                    | ✔ Expands contractions, lowercases, and deep cleaning         |
| **Multilingual Support**            | ✔ Persian + English mixed text                              | ✖ English only                                                |

---

## 🌟 Persian Text Normalizer Usage

```python
from Fa_text_normalizer import clean_text

text = "سلام!!! این یک متن چالشیی است با اعداد فارسی ۱۲۳ و انگلیسی 456. ایمیل: example.email@domain.com و لینک: https://example.com"
normalized_text = clean_text(text)
print(normalized_text)
```

**Output:**

```
سلام این یک متن چالشی است با اعداد فارسی 123 و انگلیسی 456 ایمیل: example.email@domain.com و لینک: https://example.com
```

---

## 🌟 English Text Normalizer Usage

```python
from En_text_normalizer import normalize_text

text = "Hey!!! This is a t3st ... text with emails: crazy.email@abc.com and links: https://weird-link"
normalized = normalize_text(
    text,
    mode='aggressive',
    url_mode='keep',
    email_mode='keep',
    phone_mode='keep',
    lowercase=True
)
print(normalized)
```

**Output:**

```
Hey This is a test text with emails: crazy.email@abc.com and links: https://weird-link
```

---

## ⚡ Installation

```bash
pip install -r requirements.txt
```

**Requirements:**

```
beautifulsoup4>=4.12.2
ftfy>=6.1.1
contractions>=0.1.73
urlextract>=1.6.0
phonenumbers>=8.13.12
lxml>=4.9.3
```

---

## 📄 License

MIT License – free to use and modify in your projects.


