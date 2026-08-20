import time
import traceback
from datetime import datetime

from sqlalchemy.orm import Session

from ..database import SessionLocal
from ..models import Document

from .queue import redis_client, QUEUE_NAME
from .document_processor import extract_text_from_pdf
from .chunking import chunk_text
from .embeddings import generate_embeddings
from .vector_store import add_documents


def process_document(document_id: int):

    db: Session = SessionLocal()

    try:
        print(
            f"[WORKER] Processing document {document_id}",
            flush=True
        )

        document = (
            db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

        if not document:
            print(
                f"[WORKER] Document {document_id} not found",
                flush=True
            )
            return

        # Mark as processing
        document.status = "PROCESSING"
        document.error_message = None

        db.commit()

        # --------------------------------
        # 1. Extract PDF text
        # --------------------------------

        print(
            f"[WORKER] Extracting PDF: {document.file_path}",
            flush=True
        )

        pages = extract_text_from_pdf(
            document.file_path
        )

        print(
            f"[WORKER] Pages extracted: {len(pages)}",
            flush=True
        )

        document.total_pages = len(pages)

        # --------------------------------
        # 2. Chunk document
        # --------------------------------

        chunks = chunk_text(pages)

        print(
            f"[WORKER] Chunks created: {len(chunks)}",
            flush=True
        )

        document.total_chunks = len(chunks)

        db.commit()

        if not chunks:
            raise ValueError(
                "No text chunks were extracted from the PDF"
            )

        # --------------------------------
        # 3. Generate embeddings
        # --------------------------------

        print(
            "[WORKER] Generating embeddings...",
            flush=True
        )

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = generate_embeddings(
            texts
        )

        print(
            f"[WORKER] Embeddings generated: {len(embeddings)}",
            flush=True
        )

        # --------------------------------
        # 4. Store in ChromaDB
        # --------------------------------

        print(
            "[WORKER] Inserting into ChromaDB...",
            flush=True
        )

        add_documents(
            document_id=document.id,
            chunks=chunks,
            embeddings=embeddings
        )

        print(
            "[WORKER] ChromaDB insertion completed",
            flush=True
        )

        # --------------------------------
        # 5. Mark completed
        # --------------------------------

        document.status = "COMPLETED"
        document.processed_at = datetime.utcnow()
        document.error_message = None

        db.commit()

        print(
            f"[WORKER] Document {document_id} COMPLETED",
            flush=True
        )

    except Exception as e:

        print(
            f"[WORKER] ERROR processing document {document_id}: {e}",
            flush=True
        )

        traceback.print_exc()

        try:

            document = (
                db.query(Document)
                .filter(Document.id == document_id)
                .first()
            )

            if document:

                document.status = "FAILED"

                document.retry_count = (
                    document.retry_count or 0
                ) + 1

                document.error_message = str(e)

                db.commit()

        except Exception:

            traceback.print_exc()

    finally:

        db.close()


def worker_loop():

    print(
        "[WORKER] Document worker started",
        flush=True
    )

    print(
        f"[WORKER] Listening on Redis queue: {QUEUE_NAME}",
        flush=True
    )

    while True:

        try:

            result = redis_client.blpop(
                QUEUE_NAME,
                timeout=5
            )

            if result is None:
                continue

            queue_name, document_id = result

            print(
                f"[WORKER] Received document: {document_id}",
                flush=True
            )

            process_document(
                int(document_id)
            )

        except Exception as e:

            print(
                f"[WORKER] Queue error: {e}",
                flush=True
            )

            traceback.print_exc()

            time.sleep(5)


if __name__ == "__main__":

    worker_loop()
