from fastapi import FastAPI, HTTPException, Path ,Query
import uvicorn
from starlette import status
from model.Book import Book
from service.BookService import BookRequest

app = FastAPI()
BOOKS = [
    Book(1, '1984', 'George Orwell', 1949, 'distopia', 5),
    Book(2, 'A Revolução dos Bichos', 'George Orwell', 1945, 'distopia', 4),
    Book(3, 'O Senhor dos Anéis', 'J.R.R. Tolkien', 1954, 'fantasia', 5),
    Book(4, 'Dom Casmurro', 'Machado de Assis', 1899, 'romance', 5),
    Book(5, 'Duna', 'Frank Herbert', 1965, 'ficção científica', 5)
]



@app.get("/books", status_code=status.HTTP_200_OK)
async def read_books():
    return {"books": BOOKS}


@app.get("/search/books/{book_id}", status_code=status.HTTP_200_OK)
async def search_book(book_id: int = Path(ge=1)):
    for book in BOOKS:
        if book_id == book.id:
            return {"Book": book}
    
    raise HTTPException(status_code=404, detail= f"Livro não encontrado com este id: {book_id}.")

@app.get("/books/rating/", status_code=status.HTTP_200_OK)
async def book_by_rating(book_rating: int = Query(gt=0, lt=6)):
    rating_list = []
    
    for book in BOOKS:
        if book.rating == book_rating:
            rating_list.append(book)
            continue
        
    
    if rating_list:
        return {"books": rating_list}
    else:
        raise HTTPException(status_code=404, detail=f"não existe livro com essa classificação {book_rating}!")

@app.get("/books/publish/", status_code=status.HTTP_200_OK)
async def book_by_publish(published_date: int = Query(gt=1000, lt=2100)):
    book_list = []
    
    for book in BOOKS:
        if book.published_date == published_date:
            book_list.append(book)
            continue
        
    
    if book_list:
        return {"books": book_list}
    else:
        raise HTTPException(status_code=404, detail=f"não existe livro com essa classificação {published_date}!")

@app.post("/books/create/", status_code=status.HTTP_200_OK)
async def create_book(book: BookRequest):
    new_id = BOOKS[-1].id + 1 if BOOKS else 1
    new_book = Book(new_id, **book.model_dump(exclude={"id"}))#body request com base na classe Bookrequest
    
    BOOKS.append(new_book)
    
    return {"message": "livro criado!"}


@app.put("/book/update/", status_code=status.HTTP_201_CREATED)
async def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = Book(**book.model_dump())
            
            return {"message": f"livrocom o id {book.id} atualizado"}

    raise HTTPException(status_code=404, detail= f"Não foi possivel atualizar livro")
            

@app.delete("/book/delete/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(ge=1)):
    for book in BOOKS:
        if book.id == book_id:
            BOOKS.remove(book)
            return {"Message": f"Livro com o id {book_id} apagado"}
        
    raise HTTPException(status_code=404, detail=f"Livro com o id {book_id} não encontrado")

#fastapi dev src/main.py
if __name__ == "__main__":
    uvicorn.run("main:app",port=8000, reload=True)