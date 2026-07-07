import math
def dot_product(vec_a,vec_b):
    total=0
    for word,val_a in vec_a.items():
        val_b=vec_b.get(word,0)
        total += val_a*val_b
    return total
def magnitude(vec):
    return math.sqrt(sum(val**2 for val in vec.values()))
def cosine_similarity(vec_a,vec_b):
    mag_a = magnitude(vec_a)
    mag_b = magnitude(vec_b)
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot_product(vec_a, vec_b) / (mag_a * mag_b)

if __name__ == "__main__":
    doc_vec = {"cat": 0.8, "dog": 0.2}
    query_vec = {"cat": 1.0}
    print("Similarity (mostly-cat doc vs cat query):", cosine_similarity(doc_vec, query_vec))
    doc_vec2 = {"cat": 0.1, "dog": 0.9}
    print("Similarity (mostly-dog doc vs cat query):", cosine_similarity(doc_vec2, query_vec))