from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from typing import Annotated, List
from sqlmodel import Field, SQLModel, session
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.future import select as async_select
from sqlalchemy.orm import sessionmaker
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield

app = FastAPI(lifespan=lifespan)

DATABASE_URL = "sqlite+aiosqlite:///./test.db"
engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionlocal=sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Models
class ItemBase(SQLModel):
    name:str
    description:str

class ItemCreate(ItemBase):
    pass

class Item(ItemBase, table=True):
    id:int=Field(default=None, primary_key=True)

class ItemRead(ItemBase):
    id: int

# Service Layer

