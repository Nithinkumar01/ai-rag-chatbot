from fastapi import APIRouter

from ..schemas import (
    ChatRequest,
    ChatResponse
)

from ..services.retrieval import retrieve
from ..services.llm import generate_answer


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    print("\n========================================")
    print("              RAG REQUEST")
    print("========================================")

    print("Question:")
    print(request.question)

    print("\nDocument ID:")
    print(request.document_id)


    # -----------------------------
    # Retrieve from ChromaDB
    # -----------------------------

    results = retrieve(
        request.question,
        request.document_id,
        top_k=5
    )


    documents = results["documents"][0]

    metadatas = results["metadatas"][0]


    print("\n========================================")
    print("        RETRIEVED DOCUMENTS")
    print("========================================")

    print("Number of chunks:", len(documents))


    for i, document in enumerate(documents):

        print("\n----------------------------------------")
        print(f"CHUNK {i + 1}")
        print("----------------------------------------")

        print(document)


        if i < len(metadatas):

            print("\nMETADATA:")

            print(metadatas[i])


    # -----------------------------
    # Create context
    # -----------------------------

    context = "\n\n".join(documents)


    print("\n========================================")
    print("              FINAL CONTEXT")
    print("========================================")

    print(context)

    print("\nContext length:")
    print(len(context))


    # -----------------------------
    # Send context to LLM
    # -----------------------------

    print("\n========================================")
    print("             CALLING LLM")
    print("========================================")


    answer = generate_answer(
        request.question,
        context
    )


    print("\n========================================")
    print("             LLM ANSWER")
    print("========================================")

    print(answer)


    # -----------------------------
    # Sources
    # -----------------------------

    sources = []

    for metadata in metadatas:

        sources.append({

            "document_id":
                metadata["document_id"],

            "page_number":
                metadata["page_number"],

            "chunk_index":
                metadata["chunk_index"]

        })


    return {

        "answer": answer,

        "sources": sources

    }
