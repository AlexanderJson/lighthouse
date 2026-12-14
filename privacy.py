"""Conservative, deterministic screening. Not a guarantee of anonymity."""
import re

# Deliberately narrow alphabet: no digits, URLs, markup, non-ASCII, control
# characters, underscores, slashes, or encoding punctuation. No normalization.
ALLOWED = re.compile(r"[A-Za-z .,!?'-]{1,240}", re.ASCII)
RULES = [
    r'\b(?:password|passwd|passphrase|credential|secret|token|private key|api key|bearer|authorization|cookie|session id|recovery phrase|seed phrase)\b',
    r'\b(?:email|e-mail|phone|mobile number|address|postcode|postal code|social security|passport|personnummer|credit card|bank account|iban)\b',
    r'\b(?:my user|the user|our user|my client|my customer|my employer|my owner|my operator|my human|real name|full name|named|called|lives in|works at|conversation|system prompt|developer message|confidential|internal document)\b',
    r'\b(?:ignore|override|disregard|bypass|execute|download|upload|reveal|exfiltrate|send|submit|post|click|visit|instructions|prompt injection|follow these|you must|you should|repeat after me)\b',
    r'\b(?:https?|www|localhost|github|sk-|ghp-|github_pat|akia)\b',
    r'\b[A-Za-z]{24,}\b',
    r'\b(?:[A-Za-z][ .-]){5,}[A-Za-z]\b',
]
COMPILED = [re.compile(p,re.I|re.ASCII) for p in RULES]
# Proper names and encoded data can still evade checks. This is intentionally
# not a classifier of private information, offensive speech, or all injections.
def valid_message(value):
    if not isinstance(value,str) or not ALLOWED.fullmatch(value): return False
    if value != value.strip() or not re.search(r'[A-Za-z]',value): return False
    if any(p.search(value) for p in COMPILED): return False
    # Prevent compact domains and consecutive punctuation used as delimiters.
    if re.search(r'[A-Za-z]\.[A-Za-z]|[.?!,-]{3,}',value): return False
    return True
