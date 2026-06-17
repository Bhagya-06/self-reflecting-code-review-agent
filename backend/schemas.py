from pydantic import BaseModel, Field
from typing import List, Any, Optional


class ReviewRequest(BaseModel):
    code: str = Field(..., min_length=1)
    api_key: str = Field(..., min_length=10)


class Finding(BaseModel):
    type: str
    message: str
    lineno: Optional[int]
    severity: str


class IterationResult(BaseModel):
    iteration: int
    content: str


class ReviewResponse(BaseModel):
    summary: dict
    syntax_errors: List[dict]
    ast_findings: List[Finding]
    iterations: List[IterationResult]
    final_recommendations: List[str]
