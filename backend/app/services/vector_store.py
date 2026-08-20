import chromadb


client = chromadb.PersistentClient(
    path="/app/chroma_db"
)


collection = client.get_or_create_collection(
    name="documents"
)


def add_documents(
    document_id,
    chunks,
    embeddings
):

    ids = []

    documents = []

    metadatas = []

    for chunk, embedding in zip(
        chunks,
        embeddings
    ):

        chunk_id = (
            f"{document_id}_"
            f"{chunk['chunk_index']}"
        )

        ids.append(chunk_id)

        documents.append(
            chunk["text"]
        )

        metadatas.append({

            "document_id": document_id,

            "page_number": chunk[
                "page_number"
            ],

            "chunk_index": chunk[
                "chunk_index"
            ]

        })

    # Remove previous chunks for this document.
    # This makes re-processing safe.
    collection.delete(
        where={
            "document_id": document_id
        }
    )

    collection.add(

        ids=ids,

        documents=documents,

        embeddings=embeddings,

        metadatas=metadatas

    )


def search(
    embedding,
    document_id,
    top_k=5
):

    results = collection.query(

        query_embeddings=[embedding],

        n_results=top_k,

        where={
            "document_id": document_id
        }

    )

    return results
