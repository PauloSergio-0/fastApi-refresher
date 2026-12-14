from fastapi import FastAPI, HTTPException
import uvicorn
from model.Book import Book
from service.BookService import BookRequest

app = FastAPI()
BOOKS = [
    Book(1, '1984', 'George Orwell', 'distopia', 5),
    Book(2, 'A Revolução dos Bichos', 'George Orwell', 'distopia', 4),
    Book(3, 'O Senhor dos Anéis', 'J.R.R. Tolkien', 'fantasia', 5),
    Book(4, 'Dom Casmurro', 'Machado de Assis', 'romance', 5),
    Book(5, 'Duna', 'Frank Herbert', 'ficção científica', 5)
]



@app.get("/books")
async def read_books():
    return {"books": BOOKS}


@app.get("/search/books/{book_id}")
async def search_book(book_id: int):
    for book in BOOKS:
        if book_id == book.id:
            return {"Book": book}
    
    raise HTTPException(status_code=404, detail= f"Livro não encontrado com este id: {book_id}.")

@app.get("/books/")
async def book_by_rating(book_rating: int):
    rating_list = []
    
    for book in BOOKS:
        if book.rating == book_rating:
            rating_list.append(book)
            continue
        
    
    if rating_list:
        return {"books": rating_list}
    else:
        raise HTTPException(status_code=404, detail=f"não existe livro com essa classificação {book_rating}!")

@app.post("/books/create/")
async def create_book(book: BookRequest):
    new_id = BOOKS[-1].id + 1 if BOOKS else 1
    new_book = Book(new_id, **book.model_dump(exclude={"id"}))#body request com base na classe Bookrequest
    
    BOOKS.append(new_book)
    
    return {"message": "livro criado!"}


@app.put("/book/update")
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = Book(**book.model_dump())
            
            return {"message": f"livrocom o id {book.id} atualizado"}

    raise HTTPException(status_code=404, detail= f"Não foi possivel atualizar livro")
            

@app.delete("/book/delete/{book_id}/")
async def delete_book(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            BOOKS.remove(book)
            return {"Message": f"Livro com o id {book_id} apagado"}
        
    raise HTTPException(status_code=404, detail=f"Livro com o id {book_id} não encontrado")

#fastapi dev src/main.py
if __name__ == "__main__":
    uvicorn.run("main:app",port=8000, reload=True)