from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime, String, UniqueConstraint
from sqlmodel import Field, SQLModel


class Book(SQLModel, table=True):
    __tablename__ = "books"

    __table_args__ = (UniqueConstraint("isbn", name="uq_books_isbn"),)

    id: UUID = Field(default_factory=uuid4, primary_key=True)

    title: str = Field(sa_column=Column(String(200), nullable=False))

    author: str = Field(sa_column=Column(String(150), nullable=False))

    isbn: str = Field(sa_column=Column(String(20), nullable=False))

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )
