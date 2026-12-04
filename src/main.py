from fastapi import FastAPI
import uvicorn
from model.Book import Book


app = FastAPI()
BOOKS = [
    Book(1, '1984', 'George Orwell', 'distopia', 5),
    Book(2, 'A Revolução dos Bichos', 'George Orwell', 'distopia', 4),
    Book(3, 'O Senhor dos Anéis', 'J.R.R. Tolkien', 'fantasia', 5),
    Book(4, 'Dom Casmurro', 'Machado de Assis', 'romance', 5),
    Book(5, 'Duna', 'Frank Herbert', 'ficção científica', 5)
]



@app.get("/books/")
async def read_books():
    return {"books": BOOKS}

@app.post("/books/create/")
async def create_book(title: str, author: str,description: str, rating: int):
    new_book = Book((len(BOOKS) + 1),title,author,description, rating)
    
    BOOKS.append(new_book)
    
    return {"message": "livro criado!"}

#fastapi dev src/main.py
if __name__ == "__main__":
    uvicorn.run("main:app",port=8000, reload=True)