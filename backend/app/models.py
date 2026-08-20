from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    BigInteger,
    DateTime
)

from sqlalchemy.sql import func

from .database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True
    )

    name = Column(
        String
    )

    email = Column(
        String,
        unique=True
    )


class Document(Base):

    __tablename__ = "documents"

    id = Column(
        Integer,
        primary_key=True
    )

    filename = Column(
        String(255),
        nullable=False
    )

    original_filename = Column(
        String(255),
        nullable=False
    )

    file_path = Column(
        Text,
        nullable=False
    )

    file_size = Column(
        BigInteger
    )

    content_type = Column(
        String(100)
    )

    status = Column(
        String(30),
        nullable=False,
        default="NEW"
    )

    total_pages = Column(
        Integer,
        default=0
    )

    total_chunks = Column(
        Integer,
        default=0
    )

    retry_count = Column(
        Integer,
        default=0
    )

    error_message = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )

    processed_at = Column(
        DateTime
    )
