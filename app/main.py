from typing import Annotated
from sqlalchemy import text 

from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_200_OK
from app.core.config import settings
from app.core.database import get_db

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello world"}

@app.get("/health", status_code=HTTP_200_OK, tags=["Health"])
async def ready(db: Annotated[AsyncSession, Depends(get_db)]): 
    await db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "version": "1.0.0",
        "database": "connected",
    }
