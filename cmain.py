from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from typing import Annotated, List
from sqlmodel import Field, SQLModel, session, Session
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
class ItemService:
    async def create_item(self, item:ItemCreate, db: Session)->Item:
        db_item = Item(name=item.name, description=item.description)
        db.add(db_item)
        await db.commit()
        await db.refresh(db_item)
        return db_item

    async def get_item(self, item_id:int, db:session):
        async with db as session:
            statement = async_select(Item).where(Item.id == item_id)
            result = await session.execute(statement)
            item = result.scalar()
            return item

    async def get_items(self, db:Session) -> List[Item]:
        async with db as session:
            statement = async_select(Item)
            results = await session.execute(statement)
            items = results.scalars().all()
            return items

# Dependency
def get_db()-> AsyncSession:
    db = AsyncSessionlocal()
    try:
        yield db
    finally:
        db.close()

def get_item_service():
    return ItemService()

db_dependency = Annotated[Session, Depends(get_db)]
item_service_dependency =Annotated[Session, Depends(get_item_service)]