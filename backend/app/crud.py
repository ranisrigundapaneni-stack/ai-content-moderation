import json
import os
import random
import re
from pathlib import Path

import requests
from dotenv import load_dotenv
from sqlalchemy.orm import Session

from backend import models, schemas

from backend.app.moderation_service import moderate_text
import backend.app.moderation_service as moderation_service

def get_moderation_status() -> dict:
    key = moderation_service.GEMINI_API_KEY
    last_err = moderation_service.LAST_GEMINI_ERROR
    if not key:
        mode = "local-fallback"
    elif last_err:
        mode = "local-fallback"
    else:
        mode = "gemini-with-local-fallback"

    return {
        "geminiConfigured": bool(key),
        "geminiAvailable": bool(key) and last_err is None,
        "geminiLastError": last_err,
        "moderationMode": mode,
    }


def classify_text(text: str) -> tuple[str, float]:
    res = moderate_text(text)
    return res["status"], res["confidence"]




# ---------------------------------------------------------------------------
# CRUD helpers
# ---------------------------------------------------------------------------
def create_post(db: Session, post_in: schemas.PostCreate):
    label, confidence = classify_text(post_in.content)
    db_post = models.Post(
        content=post_in.content,
        label=label,
        confidence=confidence,
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def get_posts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Post).order_by(models.Post.id.desc()).offset(skip).limit(limit).all()