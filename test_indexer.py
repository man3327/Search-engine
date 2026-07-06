from indexer import Indexer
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
print("Postings for 'great':")
print(indexer.get_postings("great"))
print("\nPostings for 'python':")
print(indexer.get_postings("python"))
print("\nPostings for 'nonexistent':")
print(indexer.get_postings("nonexistent"))
print("\nIDF of 'great' (appears in 3 docs):", indexer.get_idf("great"))
print("IDF of 'python' (appears in 2 docs):", indexer.get_idf("python"))
print("\nTotal unique words indexed:", len(indexer.inverted_index))