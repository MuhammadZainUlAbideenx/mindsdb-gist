from pydantic import BaseModel
from typing import Dict

class GistCreateRequest(BaseModel):
    description: str
    public: bool
    files: Dict[str, Dict[str, str]]
