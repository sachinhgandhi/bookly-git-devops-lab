from fastapi import FastAPI

from app.book_read import router as book_read_router
from app.book_write import router as book_write_router
from app.health import router as health_router

app = FastAPI(title="Bookly API")

app.include_router(book_write_router)
app.include_router(book_read_router)
app.include_router(health_router)


@app.get("/")
def root():
    return {"message": "Bookly API"}
