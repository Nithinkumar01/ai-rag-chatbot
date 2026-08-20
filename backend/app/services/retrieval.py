from .embeddings import generate_embeddings

from .vector_store import search


def retrieve(
    question,
    document_id,
    top_k=5
):

    embedding = generate_embeddings([
        question
    ])[0]

    results = search(
        embedding,
        document_id,
        top_k
    )

    return results
