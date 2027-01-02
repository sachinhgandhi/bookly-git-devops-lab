from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import Book

router = APIRouter(prefix="/books", tags=["Books"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[Book])
def list_books(session: SessionDep):
    statement = select(Book).order_by(Book.created_at, Book.id)
    return session.exec(statement).all()


@router.get("/{book_id}", response_model=Book)
def get_book(book_id: UUID, session: SessionDep):
    book = session.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found",
        )

    return book


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_book(book_id: UUID, session: SessionDep):
    book = session.get(Book, book_id)

    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found",
        )

    session.delete(book)
    session.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)
