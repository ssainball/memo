from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field


class MemoInput(BaseModel):
title: str = Field(..., min_length=1, max_length=100, description="메모 제목")
content: str = Field(..., min_length=1, description="메모 본문")
tags: list[str] = Field(default_factory=list, description="태그 목록")


class MemoUpdateInput(BaseModel):
title: Optional[str] = Field(default=None, min_length=1, max_length=100)
content: Optional[str] = Field(default=None, min_length=1)
tags: Optional[list[str]] = Field(default=None)


class MemoResponse(BaseModel):
id: int
title: str
content: str
tags: list[str]
created_at: datetime
updated_at: datetime


class MemoItem(MemoResponse):
@classmethod
def from_input(cls, memo_id: int, data: MemoInput) -> "MemoItem":
    now = datetime.now(timezone.utc)
    return cls(
        id=memo_id,
        title=data.title,
        content=data.content,
        tags=list(data.tags),
        created_at=now,
        updated_at=now,
    )

def apply_update(self, data: MemoUpdateInput) -> None:
    if data.title is not None:
        self.title = data.title
    if data.content is not None:
        self.content = data.content
    if data.tags is not None:
        self.tags = list(data.tags)
    self.updated_at = datetime.now(timezone.utc)