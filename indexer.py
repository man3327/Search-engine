from tfidf import process_document, compute_tf, compute_idf
from document import Document

class Indexer:
    def __init__(self):
        self.documents = {}
        self.inverted_index={}
        self.idf_scores={}
        self.doc_tokens={}
        self.next_id = 0
    def add_document(self, title, text):
        doc_id=self.next_id
        self.documents[doc_id] = Document(doc_id, title, text)
        self.doc_tokens[doc_id] = process_document(text)
        self.next_id+=1
        return doc_id
    def build_index(self):
        all_tokens_list = list(self.doc_tokens.values())
        self.idf_scores = compute_idf(all_tokens_list)
        self.inverted_index = {}
        for doc_id, tokens in self.doc_tokens.items():
            for token in tokens:
                if token not in self.inverted_index:
                    self.inverted_index[token] = []
                if doc_id not in self.inverted_index[token]:
                    self.inverted_index[token].append(doc_id)
    def get_postings(self, word):
        return self.inverted_index.get(word, [])
    def get_idf(self, word):
        return self.idf_scores.get(word, 0)