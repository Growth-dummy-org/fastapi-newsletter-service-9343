from pydantic import BaseModel


class Newsletter(BaseModel):
    id: int
    name: str
    done: bool = False
    rating: str | None = None
