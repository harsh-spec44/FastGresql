from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Annotated

app = FastAPI()

class choicebase(BaseModel):
    choice_text: str
    is_correct: bool

class questionbase(BaseModel):
    question_text: str
    choices: List[choicebase]