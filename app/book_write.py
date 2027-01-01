from datetime import UTC, datetime
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from sqlmodel import Session

from app.database import get_session
from app.models import Book

router = APIRouter(prefix="/books", tags=["Books"])

SessionDep = Annotated[Session, Depends(get_session)]


class BookPayload(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=150)
    isbn: str = Field(min_length=1, max_length=20)


@router.post("", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookPayload, session: SessionDep):
    book = Book(**payload.model_dump())

    session.add(book)
    session.commit()
    session.refresh(book)

    return book


@router.put("/{book_id}", response_model=Book)
def update_book(
    book_id: UUID,
    payload: BookPayload,
    session: SessionDep,
):
    book = session.get(Book, book_id)

    book.title = payload.title
    book.author = payload.author
    book.isbn = payload.isbn
    book.updated_at = datetime.now(UTC)

    session.add(book)
    session.commit()
    session.refresh(book)

    return book
