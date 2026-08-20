from datetime import datetime

from pydantic import BaseModel


class DocumentResponse(BaseModel):

    id: int

    filename: str

    original_filename: str

    status: str

    total_pages: int

    total_chunks: int

    created_at: datetime

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):

    question: str

    document_id: int


class Source(BaseModel):

    document_id: int

    page_number: int

    chunk_index: int


class ChatResponse(BaseModel):

    answer: str

    sources: list[Source]
