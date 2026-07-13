from pydantic import BaseModel


class ChapterCreate(BaseModel):
    novel_id: int
    chapter_number: int
    title: str
    content: str


class ChapterResponse(BaseModel):
    id: int
    novel_id: int
    chapter_number: int
    title: str
    content: str

    class Config:
        from_attributes = True