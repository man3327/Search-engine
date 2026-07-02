import re
def clean_data(text):
    text= text.lower()
    text = re.sub(r'[^a-z\s]',' ',text)
    return text
def tokenize(text):
    text = clean_data(text)
    words = text.split()
    return words
STOPWORDS ={
    'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
    'i', 'you', 'he', 'she', 'it', 'we', 'they', 'this', 'that', 'these', 'those',
    'and', 'or', 'but', 'if', 'so', 'to', 'of', 'in', 'on', 'at', 'for', 'with',
    'as', 'by', 'from', 'about', 'do', 'does', 'did', 'not', 's', 't', 'don'
}
def remove_stopwords(tokens):
    return [word for word in tokens if word not in STOPWORDS]
if __name__ == "__main__":
    samples = [
         "The Quick fox! It's fast.",
        "Python's syntax is clean, readable, and beginner-friendly.",
        "COVID-19 cases rose by 15% in 2021.",
        "   Multiple   spaces   and\ttabs\nand newlines.",
        "",
    ]
    for sample in samples:
        tokens = tokenize(sample)
        filtered_tokens = remove_stopwords(tokens)
        print(f"input:{sample!r}")
        print(f"->{filtered_tokens}")