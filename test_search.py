from indexer import Indexer
from searcher import Searcher

sample_docs = [
    ("Cats", "The cat sat on the mat"),
    ("Dogs", "The dog played in the park"),
    ("Pets", "Cats and dogs are great pets"),
    ("Python", "Python is a great programming language"),
    ("Programming", "Programming in Python is fun and productive"),
    ("Fitness", "Running and swimming are great exercises"),
    ("Cooking", "Cooking pasta requires boiling water"),
    ("Travel", "Traveling to Japan was an amazing experience"),
    ("Music", "Playing guitar and piano is relaxing"),
    ("Science", "Physics and chemistry are fascinating sciences"),
]

indexer = Indexer()
for title, text in sample_docs:
    indexer.add_document(title, text)
indexer.build_index()

searcher = Searcher(indexer)

test_queries = [
    "python programming",
    "cats and dogs",
    "great exercise",
    "nonexistent gibberish word",
]

for query in test_queries:
    print(f"\nQuery: '{query}'")
    results = searcher.search(query)
    if not results:
        print("  No results found.")
    for doc_id, score in results:
        doc = indexer.documents[doc_id]
        print(f"  [{score:.3f}] {doc.title}: {doc.text}")