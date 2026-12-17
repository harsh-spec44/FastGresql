from fastapi import FastAPI, status,  HTTPException, Depends
from pydantic import BaseModel
from typing import List, Annotated
import models
from database import engine, SessionLocal
from sqlalchemy.orm import Session
import auth

app = FastAPI()
app.include_router(auth.router)

models.Base.metadata.create_all(bind=engine)

class choicebase(BaseModel):
    choice_text: str
    is_correct: bool

class questionbase(BaseModel):
    question_text: str
    choices: List[choicebase]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@app.get("/", status_code=status.HTTP_200_OK)
async def user(user:None, db:db_dependency):
    if user is None:
        raise HTTPException(status_code=401,
                            detail='Authentication Failed')
    return {"User":user}

