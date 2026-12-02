from fastapi import FastAPI
import uvicorn


app = FastAPI()
BOOKS = []

@app.get("/books/")
async def read_books():
    return {"books": BOOKS}


#fastapi dev src/main.py
if __name__ == "__main__":
    uvicorn.run("main:app",port=8000, reload=True)