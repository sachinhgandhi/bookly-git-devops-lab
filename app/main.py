from fastapi import FastAPI

app = FastAPI(title="Bookly API")


@app.get("/")
def root():
    return {"message": "Bookly API"}
