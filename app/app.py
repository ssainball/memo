from fastapi import FastAPI, HTTPException, status
from app.memo_model import MemoInput, MemoItem, MemoResponse, MemoUpdateInput

app = FastAPI(title="Luxury Memo & Comment API")

_memos: dict[int, MemoItem] = {}
_next_id = 1


def _seed_sample_data() -> None:
    global _next_id
    samples = [
        MemoInput(
            title="프라다 백 댓글 관리",
            content="200만 원대 프로모션 게시글 문의 응대 및 배송·정품 문의 우선 처리",
            price=2_000_000,
            purchase_count=0,
            target_ages=["30대", "40대"],
            target_regions=["서울", "경기", "부산"],
            comments=[
                "[30대/서울] 재고 입고 일정 문의 -> 오늘 중 입고 예정 안내 완료",
                "[40대/부산] 매장 픽업 가능 여부 -> 예약 안내 댓글 등록",
            ],
            tags=["프라다", "200만원", "댓글관리"],
        ),
        MemoInput(
            title="구찌 백 댓글 관리",
            content="100만 원대 입문 라인 실제 구매 3명 완료 및 구매 후기 관리",
            price=1_000_000,
            purchase_count=3,
            target_ages=["20대", "30대"],
            target_regions=["서울", "대구", "인천"],
            comments=[
                "[구매자1] 너무좋아요",
                "[구매자2] 너무좋아요",
                "[구매자3] 보통이여요",
            ],
            tags=["구찌", "100만원", "구매3명", "댓글관리"],
        ),
    ]
    for item in samples:
        _memos[_next_id] = MemoItem.from_input(_next_id, item)
        _next_id += 1


_seed_sample_data()


@app.get("/")
def read_root():
    return {"status": "ok", "count": len(_memos)}


@app.get("/memos", response_model=list[MemoResponse])
def list_memos():
    return list(_memos.values())


@app.get("/memos/{memo_id}", response_model=MemoResponse)
def get_memo(memo_id: int):
    memo = _memos.get(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    return memo


@app.post("/memos", response_model=MemoResponse, status_code=status.HTTP_201_CREATED)
def create_memo(payload: MemoInput):
    global _next_id
    memo = MemoItem.from_input(_next_id, payload)
    _memos[_next_id] = memo
    _next_id += 1
    return memo


@app.patch("/memos/{memo_id}", response_model=MemoResponse)
def update_memo(memo_id: int, payload: MemoUpdateInput):
    memo = _memos.get(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    memo.apply_update(payload)
    return memo


@app.post("/memos/{memo_id}/comments", response_model=MemoResponse)
def add_comment(memo_id: int, comment: str):
    memo = _memos.get(memo_id)
    if not memo:
        raise HTTPException(status_code=404, detail="Memo not found")
    memo.comments.append(comment)
    memo.apply_update(MemoUpdateInput())
    return memo


@app.delete("/memos/{memo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_memo(memo_id: int):
    if memo_id not in _memos:
        raise HTTPException(status_code=404, detail="Memo not found")
    del _memos[memo_id]