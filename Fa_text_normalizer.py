import re
from html import unescape
from ftfy import fix_text
from bs4 import BeautifulSoup

FA_NUMS = '۰۱۲۳۴۵۶۷۸۹'
EN_NUMS = '0123456789'
FA_TO_EN_NUM = str.maketrans(FA_NUMS, EN_NUMS)

def replace_fa_numbers(text: str) -> str:
    return text.translate(FA_TO_EN_NUM)

def normalize_arabic_chars(text: str) -> str:
    replacements = {
        'ك': 'ک',
        'ي': 'ی',
        'ۀ': 'ه',
        'ة': 'ه',
    }
    for arabic, persian in replacements.items():
        text = text.replace(arabic, persian)
    return text


def strip_embedded_numbers(token: str) -> str:
    if re.match(r'https?://', token) or re.match(r'\S+@\S+', token):
        return token
    if re.search(r'[a-zA-Zآ-ی]', token) and re.search(r'\d', token):
        return re.sub(r'\d+', '', token)
    return token

def clean_text(text: str) -> str:
    text = fix_text(text)
    text = unescape(text)
    text = BeautifulSoup(text, "html.parser").get_text(separator=' ')
    text = normalize_arabic_chars(text)
    text = replace_fa_numbers(text)
    text = re.sub(r'(.)\1{2,}', r'\1', text)
    text = re.sub(r'[\u0000-\u001F\u007F-\u009F]', '', text)
    allowed_chars = r'[^آ-یa-zA-Z0-9\s.,!?@:/#&=%~+\-_<>\[\]()\u200c]'
    text = re.sub(allowed_chars, '', text)
    tokens = text.split()
    tokens = [strip_embedded_numbers(token) for token in tokens]
    text = ' '.join(tokens)
    text = re.sub(r'\s+', ' ', text).strip()

    return text


