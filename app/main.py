from fastapi import FastAPI

from app.book_write import router as book_write_router

app = FastAPI(title="Bookly API")

app.include_router(book_write_router)


@app.get("/")
def root():
    return {"message": "Bookly API"}
