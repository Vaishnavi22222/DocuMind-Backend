import numpy as np


def cosine_similarity(vector_a, vector_b):

    vector_a = np.array(vector_a)
    vector_b = np.array(vector_b)

    dot_product = np.dot(vector_a, vector_b)

    magnitude_a = np.linalg.norm(vector_a)
    magnitude_b = np.linalg.norm(vector_b)

    similarity = dot_product / (magnitude_a * magnitude_b)

    return float(similarity)

if __name__ == "__main__":

    vector_a = [1, 2, 3]
    vector_b = [1, 2, 3]
    vector_c = [3, 2, 1]

    print("Same vectors:", cosine_similarity(vector_a, vector_b))
    print("Different vectors:", cosine_similarity(vector_a, vector_c))