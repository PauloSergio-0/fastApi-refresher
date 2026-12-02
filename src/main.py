from fastapi import FastAPI
import uvicorn
from data.books import BOOKS

app = FastAPI()

@app.get('/books')
async def read_All_dBooks():
    return BOOKS

@app.get('/books/search/{book_title}')
async def searchTitle(book_title: str):
    message = {"message": f"erro"}
    
    for book in BOOKS:
        
        if book_title.casefold() in book['title'].casefold():
            
            if book_title.casefold() == '1984':
                message ={"message": f"O livro {book_title.casefold()} é o meu livro favorito!"}
                break
            else:
                message ={"message": f"O livro {book_title.casefold()} está disponivel"}
                break
        else:
            message ={"message": f"O livro {book_title.casefold()} não está disponivel"}
    
    return message
        
@app.get('/books/search/{author}/{category}')
def search_author(author: str, category: str):
    author_filter = []
    for i in BOOKS:
        if i['author'].casefold() == author.casefold() and i['category'].casefold() == category.casefold():
            author_filter.append(i)     

    if author_filter:       
        return {"Books": author_filter}
    else:
        return {"Books": f"Nenhum livro encontrado com {author} como autor na categoria {category}"}
    
@app.get('/books/search/{author}/')
def search_author(author: str):
    author_filter = []
    for i in BOOKS:
        if i['author'].casefold() == author.casefold():
            author_filter.append(i)     

    if author_filter:       
        return {"Books": author_filter}
    else:
        return {"Books": f"Nenhum livro encontrado com {author}"}

@app.get('/books/search/')
def search_category(category: str):
    category_filter = []
    for i in BOOKS:
        if i['category'].casefold() == category.casefold():
            category_filter.append(i)     

    if category_filter:       
        return {"Books": category_filter}
    else:
        return {"Books": f"Nenhum livro encontrado na categoria {category}"}
        
            
@app.get("/books/{book_id}")
def searchBook(book_id):
    return {'message': book_id}


@app.post("/books/create/")
async def create_book(title: str, author: str, category: str):
    
    if title and author and category:
        book = {"title": title,"author": author ,"category": category}
        BOOKS.append(book)
        return {"message": "Livro criado"}
    else:
        return {"message", "Erro ao criar livro"}    
    

@app.put("/books/update/")
async def update_book(title: str,  category: str):
    for book in BOOKS:
        if book['title'].casefold() == title.casefold():
            book['category']= category
            break
    return {"message": "dados enviados"}


@app.delete("/books/delete/")
async def update_book(title: str):
    for book in BOOKS:
        if book['title'].casefold() == title.casefold():
            BOOKS.remove(book)
            break
    return {"message": "titulo apagado"}
    
    

#fastapi dev src/main.py
if __name__ == "__main__":
    uvicorn.run("main:app",port=8000, reload=True)