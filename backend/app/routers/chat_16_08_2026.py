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


    results = retrieve(

        request.question,

        request.document_id,

        top_k=5

    )

    documents = results[
        "documents"
    ][0]

    metadatas = results[
        "metadatas"
    ][0]

    context = "\n\n".join(
        documents
    )

    answer = generate_answer(
        request.question,
        context
    )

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
