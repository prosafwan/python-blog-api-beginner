from typing import Generic, TypeVar, List
from pydantic import BaseModel
from typing import Optional

T = TypeVar("T")

class APIResponse(BaseModel, Generic[T]):
    status: str
    message:Optional[str] = None
    code: int
    items: List[T]
