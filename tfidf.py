import math
from tokenizer import tokenize, remove_stopwords
def process_document(text):
    tokens = tokenize(text)
    filtered_tokens = remove_stopwords(tokens)
    return filtered_tokens

def compute_tf(tokens):
    tf_dict = {}
    total_docs = len(tokens)
    if(total_docs == 0):
        return tf_dict
    for token in tokens:
        tf_dict[token] = tf_dict.get(token,0)+1
    for token in tf_dict:
        tf_dict[token] = tf_dict[token] / total_docs
    return tf_dict

def compute_idf(documents):
    idf_dict = {}
    total_docs = len(documents)
    if total_docs == 0:
        return idf_dict
    for doc in documents:
        if isinstance(doc, str):
            tokens = set(process_document(doc))
        else:
            tokens = set(doc)
        for token in tokens:
            idf_dict[token] = idf_dict.get(token, 0) + 1
    for token in idf_dict:
        idf_dict[token] = math.log(total_docs / (1 + idf_dict[token]))
    return idf_dict
def compute_tfidf(tf_dict, idf_dict):
    tfidf_dict = {}
    for token, tf_value in tf_dict.items():
        idf_value = idf_dict.get(token, 0)
        tfidf_dict[token] = tf_value * idf_value
    return tfidf_dict
if __name__ == "__main__":
    documents = [
        "The quick brown fox jumps over the lazy dog.",
        "Python is a popular programming language.",
        "Natural Language Processing is a fascinating field.",
        "The COVID-19 pandemic has affected the world.",
        "Machine learning and deep learning are subsets of AI."
    ]
    idf_dict = compute_idf(documents)
    for doc in documents:
        tokens = process_document(doc)
        tf_dict = compute_tf(tokens)
        tfidf_dict = compute_tfidf(tf_dict, idf_dict)
        print(f"Document: {doc}")
        print(f"TF-IDF: {tfidf_dict}\n")