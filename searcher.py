from tfidf import process_document, compute_tf
from similarity import cosine_similarity
class Searcher:
    def __init__(self,indexer):
        self.indexer = indexer
    def get_candidate_doc_ids(self,query_tokens):
        candidate_ids =set()
        for word in query_tokens:
            postings = self.indexer.get_postings(word)
            candidate_ids.update(postings)
        return candidate_ids
    def vectorize_query(self,query_tokens):
        tf_scores = compute_tf(query_tokens)
        vector ={}
        for word, tf in tf_scores.items():
            idf = self.indexer.get_idf(word)
            vector[word] = tf * idf
        return vector
    def vectorize_document(self,doc_id):
        vector = {}
        for word, postings in self.indexer.inverted_index.items():
            if doc_id in postings:
                tf_val = postings[doc_id]
                idf_val = self.indexer.get_idf(word)
                vector[word] = tf_val * idf_val
        return vector
    def search(self,query,top_k=5):
        query_tokens = process_document(query)
        if not query_tokens:
            return []
        candidate_ids = self.get_candidate_doc_ids(query_tokens)
        if not candidate_ids:
            return []
        query_vector =self.vectorize_query(query_tokens)
        results = []
        for doc_id in candidate_ids:
            doc_vector= self.vectorize_document(doc_id)
            score= cosine_similarity(query_vector, doc_vector)
            results.append((doc_id, score))
        results.sort(key=lambda x: -x[1])
        return results[:top_k]