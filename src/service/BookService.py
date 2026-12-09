from pydantic import BaseModel,Field
from model.Book import Book


class bookService:
    def BookRequest(BaseModel):
        title: str = Field(min_length=3)
        author: str =  Field(min_length=1)
        description: str = Field(min_length=10, max_length='100')
        rating: int = Field(gt=-1, lt=6)
        
        
        