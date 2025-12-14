from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize(texts):
    """
    Converts a list of text documents into TF-IDF vectors
    """

    vectorizer = TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2)
    )

    vectors = vectorizer.fit_transform(texts)
    return vectors
