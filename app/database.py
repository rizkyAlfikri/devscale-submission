import os

from dotenv import load_dotenv  
from sqlmodel import SQLModel, Field, Session, create_engine

load_dotenv(override=True)

engine = create_engine(os.getenv("DATABASE_URL") or "sqlite:///./test.db", echo=True)    

def get_db_session():
    with Session(engine) as session:
        yield session

class BookModel(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True, index=True)
    name: str = Field(..., description="The name of the Book")
    description: str = Field(None, description="A brief description of the Book")
    is_active: bool = Field(True, description="Indicates if the Book is active")

class BookCreateModel(SQLModel):
    name: str = Field(..., description="The name of the Book")
    description: str = Field(None, description="A brief description of the Book")
    is_active: bool = Field(True, description="Indicates if the Book is active")

class BookReadModel(BookModel):
    id: int = Field(..., description="The unique identifier of the Book")
    name: str = Field(..., description="The name of the Book")
    description: str = Field(None, description="A brief description of the Book")