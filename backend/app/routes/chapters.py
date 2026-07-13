from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.chapter import Chapter
from app.schemas.chapter import (
    ChapterCreate,
    ChapterResponse
)

router = APIRouter(
    prefix="/chapters",
    tags=["Chapters"]
)


@router.post("/", response_model=ChapterResponse)
def create_chapter(
    chapter: ChapterCreate,
    db: Session = Depends(get_db)
):
    db_chapter = Chapter(**chapter.model_dump())

    db.add(db_chapter)
    db.commit()
    db.refresh(db_chapter)

    return db_chapter


@router.get("/novels/{novel_id}/chapters", response_model=list[ChapterResponse])
def get_chapters_by_novel(
    novel_id: int,
    db: Session = Depends(get_db)
):
    return (
        db.query(Chapter)
        .filter(Chapter.novel_id == novel_id)
        .order_by(Chapter.chapter_number)
        .all()
    )

@router.get(
    "/novels/{novel_id}/chapters/{chapter_number}",
    response_model=ChapterResponse
)
def get_chapter(
    novel_id: int,
    chapter_number: int,
    db: Session = Depends(get_db)
):
    chapter = (
        db.query(Chapter)
        .filter(
            Chapter.novel_id == novel_id,
            Chapter.chapter_number == chapter_number
        )
        .first()
    )

    if not chapter:
        raise HTTPException(
            status_code=404,
            detail="Chapter not found"
        )

    return chapter


@router.delete("/novels/{novel_id}/chapters/{chapter_number}")
def delete_chapter(
    novel_id: int,
    chapter_number: int,
    db: Session = Depends(get_db)
):
    chapter = (
        db.query(Chapter)
        .filter(
            Chapter.novel_id == novel_id,
            Chapter.chapter_number == chapter_number
        )
        .first()
    )

    if not chapter:
        raise HTTPException(
            status_code=404,
            detail="Chapter not found"
        )

    db.delete(chapter)
    db.commit()

    return {
        "message": "Chapter deleted"
    }