from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, Field, model_validator

INTENT = Literal["rag","sql","hybrid","web_fallback"]
FEATURE= Literal['security', 'rerank', 'dense', 'sparse', 'hybrid', 'sql', 'self_rag', 'hybrid_rag_sql', 'crag', 'hyde', 'wild', 'baseline']

class Golden(BaseModel):
    id: str = Field(..., pattern=r"^q-d{3}$")
    question: str= Field(..., min_length=1)
    intent: INTENT
    golden_sources: list[str] = Field(..., min_length=1)
    golden_answer_keywords: list[str] = Field(..., min_length=1)
    demostrates_feature: FEATURE
    expected_baseline: Literal["pass","fail"]
    expected_with_feature: Literal["pass"]
    notes: str
    forbidden_keywords: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def check_expected_with_feature(self) -> "Golden":
        """Ensure expected_with_feature is always 'pass'."""
        if self.expected_with_feature != "pass":
            raise ValueError("expected_with_feature must be 'pass")
        return self