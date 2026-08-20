import os
import uuid

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from ..database import get_db

from ..models import Document

from ..schemas import DocumentResponse

from ..services.queue import enqueue_document


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


UPLOAD_DIR = "/app/uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post(
    "/upload",
    response_model=DocumentResponse
)
async def upload_document(

    file: UploadFile = File(...),

    db: Session = Depends(get_db)

):

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="Filename required"
        )

    if not file.filename.lower().endswith(
        ".pdf"
    ):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files supported"
        )

    unique_name = (
        f"{uuid.uuid4()}_"
        f"{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_name
    )

    content = await file.read()

    with open(
        file_path,
        "wb"
    ) as f:

        f.write(content)

    document = Document(

        filename=unique_name,

        original_filename=file.filename,

        file_path=file_path,

        file_size=len(content),

        content_type=file.content_type,

        status="NEW"

    )

    db.add(document)

    db.commit()

    db.refresh(document)

    enqueue_document(
        document.id
    )

    return document



@router.get(
    "/{document_id}",
    response_model=DocumentResponse
)
def get_document(

    document_id: int,

    db: Session = Depends(get_db)

):

    document = db.query(
        Document
    ).filter(
        Document.id == document_id
    ).first()

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document

