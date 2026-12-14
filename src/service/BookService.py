from pydantic import BaseModel, Field
from typing  import Optional


class BookRequest(BaseModel):
    id : Optional[int] = Field(description='id do livro', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    published_date: int = Field(ge=1000, le=2100)
    description: Optional[str] = Field(description="Não é nescessario para a criação", default= None,min_length=10, max_length=100)
    rating: int = Field(ge=0, le=5)

    model_config= {
        "json_schema_extra": {
            "example": {
                "id": 0,
                "title": "Titulo teste",
                "author": "teste autor",
                "published_date":1000,
                "description": "descrição teste",
                "rating": 5
            }
        }
    }