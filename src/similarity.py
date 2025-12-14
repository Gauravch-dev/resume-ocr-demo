from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(vectors):
    """
    Calculates cosine similarity between
    resume vector and job description vector
    """

    similarity_score = cosine_similarity(vectors[0], vectors[1])
    return similarity_score[0][0]
