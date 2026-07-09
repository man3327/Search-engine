import json
from indexer import Indexer
from searcher import Searcher

with open("documents.json","r",encoding="utf-8") as f:
    docs = json.load(f)
print(f"Loaded {len(docs)} documents")
indexer = Indexer()
for doc in docs:
    indexer.add_document(doc["title"],doc["text"])

import time
start = time.time()
indexer.build_index()
elapsed = time.time() - start
print(f"Indexing took {elapsed:.3f} seconds")
print(f"Vocabulary size: {len(indexer.inverted_index)} unique terms")

searcher = Searcher(indexer)

test_queries = [
    "programming language",
    "world war",
    "space and planets",
    "famous scientist",
    "sports competition",
]

for query in test_queries:
    print(f"\nQuery: '{query}'")
    results = searcher.search(query, top_k=5)
    if not results:
        print("  No results found.")
    for doc_id, score in results:
        doc = indexer.documents[doc_id]
        print(f"  [{score:.3f}] {doc.title}")