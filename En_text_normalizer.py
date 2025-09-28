import re
import unicodedata
from html import unescape
from ftfy import fix_text
from bs4 import BeautifulSoup
import contractions
from urlextract import URLExtract
import phonenumbers

SMART_QUOTES = {
    '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
    '\u2013': '-', '\u2014': '-', '\u2026': '...', '\u00A0': ' '
}
CONTROL_CHAR_PATTERN = re.compile(r'[\u0000-\u001F\u007F-\u009F]')
url_extractor = URLExtract()

def replace_smart_chars(text: str) -> str:
    for k, v in SMART_QUOTES.items():
        text = text.replace(k, v)
    return text

def remove_control_chars(text: str) -> str:
    return CONTROL_CHAR_PATTERN.sub('', text)

def strip_html(text: str) -> str:
    soup = BeautifulSoup(text, "html.parser")
    return soup.get_text(separator=' ')

def mask_urls(text: str, mode='keep') -> str:
    urls = set(url_extractor.find_urls(text))
    for u in urls:
        if mode == 'mask':
            text = text.replace(u, '<URL>')
        elif mode == 'remove':
            text = text.replace(u, '')
    return text

def mask_emails(text: str, mode='keep') -> str:
    email_re = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')
    if mode == 'mask':
        return email_re.sub('<EMAIL>', text)
    elif mode == 'remove':
        return email_re.sub('', text)
    return text

def find_and_mask_phones(text: str, mode='keep', default_region=None) -> str:
    if mode == 'keep':
        return text
    tokens = re.split(r'(\s+)', text)
    out = []
    for t in tokens:
        try:
            pn = phonenumbers.parse(t, default_region)
            if phonenumbers.is_possible_number(pn):
                if mode == 'mask':
                    out.append('<PHONE>')
                continue
        except Exception:
            pass
        out.append(t)
    return ''.join(out)

def normalize_whitespace(text: str, keep_paragraphs=True) -> str:
    if keep_paragraphs:
        paras = [re.sub(r'\s+', ' ', p).strip() for p in text.splitlines() if p.strip()]
        return '\n\n'.join(paras)
    return re.sub(r'\s+', ' ', text).strip()

def expand_contractions(text: str) -> str:
    return contractions.fix(text)

def normalize_numbers(text: str) -> str:
    return re.sub(r'(?<=\d),(?=\d{3}\b)', '', text)

def clean_text_keep_letters(text: str) -> str:
    text = re.sub(r'[^a-zA-Z0-9\s.,!?@:/\-]', '', text)

    def strip_numbers(token):
        if re.search(r'[a-zA-Z]', token) and re.search(r'\d', token):
            return re.sub(r'\d+', '', token)
        return token

    tokens = text.split()
    cleaned_tokens = [strip_numbers(t) for t in tokens]
    return ' '.join(cleaned_tokens)

def normalize_text(
    text: str,
    mode: str = 'conservative',
    url_mode: str = 'keep',
    email_mode: str = 'keep',
    phone_mode: str = 'keep',
    lowercase: bool = False,
    expand_contr: bool = False,
    keep_paragraphs: bool = True
) -> str:
    text = fix_text(text)
    text = unescape(text)
    text = strip_html(text)
    text = unicodedata.normalize('NFKC', text)
    text = remove_control_chars(text)
    text = replace_smart_chars(text)
    text = re.sub(r'\.{2,}', '...', text)
    text = mask_urls(text, mode=url_mode)
    text = mask_emails(text, mode=email_mode)
    text = find_and_mask_phones(text, mode=phone_mode)
    text = normalize_whitespace(text, keep_paragraphs=keep_paragraphs)
    text = clean_text_keep_letters(text)
    if mode == 'aggressive' or expand_contr:
        try:
            text = expand_contractions(text)
        except Exception:
            pass
        text = normalize_numbers(text)
        if lowercase:
            text = text.lower()
    elif lowercase:
        text = text.lower()
    return text

