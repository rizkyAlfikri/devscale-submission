from pydantic import BaseModel, Field


class Book(BaseModel):
    id: int = Field(..., description="The unique identifier of the Book")
    name: str = Field(..., description="The name of the Book")
    description: str = Field(..., description="A brief description of the Book")
    is_active: bool = Field(True, description="Indicates if the Book is active")


class BookCreate(BaseModel):
    name: str = Field(..., description="The name of the Book")
    description: str = Field(..., description="A brief description of the Book")
    is_active: bool = Field(True, description="Indicates if the Book is active")


class BookRead(Book):
    id: int = Field(..., description="The unique identifier of the Book")
    name: str = Field(..., description="The name of the Book")
    description: str = Field(..., description="A brief description of the Book")
    is_active: bool = Field(True, description="Indicates if the Book is active")

