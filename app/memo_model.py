from datetime import datetime, timezone
from typing import Optional
from pydantic import BaseModel, Field


class MemoInput(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    content: str = Field(..., min_length=1)
    price: int = Field(..., ge=0)
    target_ages: list[str] = Field(default_factory=list)
    target_regions: list[str] = Field(default_factory=list)
    comments: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)


class MemoUpdateInput(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    content: Optional[str] = Field(default=None, min_length=1)
    price: Optional[int] = Field(default=None, ge=0)
    target_ages: Optional[list[str]] = Field(default=None)
    target_regions: Optional[list[str]] = Field(default=None)
    comments: Optional[list[str]] = Field(default=None)
    tags: Optional[list[str]] = Field(default=None)


class MemoResponse(BaseModel):
    id: int
    title: str
    content: str
    price: int
    target_ages: list[str]
    target_regions: list[str]
    comments: list[str]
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
            price=data.price,
            target_ages=list(data.target_ages),
            target_regions=list(data.target_regions),
            comments=list(data.comments),
            tags=list(data.tags),
            created_at=now,
            updated_at=now,
        )

    def apply_update(self, data: MemoUpdateInput) -> None:
        if data.title is not None:
            self.title = data.title
        if data.content is not None:
            self.content = data.content
        if data.price is not None:
            self.price = data.price
        if data.target_ages is not None:
            self.target_ages = list(data.target_ages)
        if data.target_regions is not None:
            self.target_regions = list(data.target_regions)
        if data.comments is not None:
            self.comments = list(data.comments)
        if data.tags is not None:
            self.tags = list(data.tags)
        self.updated_at = datetime.now(timezone.utc)