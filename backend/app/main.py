from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List

from backend.database import engine, Base, get_db
from backend.schemas import PostCreate, PostResponse
from backend.app.crud import create_post, get_moderation_status, get_posts
from sqlalchemy.orm import Session


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Content Moderation API")

# Allow CORS for frontend development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", **get_moderation_status()}


@app.post("/moderate", response_model=PostResponse)
def moderate(post: PostCreate, db: Session = Depends(get_db)):
    try:
        db_post = create_post(db, post)
        return db_post
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history", response_model=List[PostResponse])
def history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    posts = get_posts(db, skip=skip, limit=limit)
    return posts
