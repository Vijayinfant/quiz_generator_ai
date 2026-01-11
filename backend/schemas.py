from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class QuizRequest(BaseModel):
    url: str

class QuestionOption(BaseModel):
    # Depending on how flexible we want to be, usually options are list of strings
    # But for the DB we might store them differently. 
    # Let's assume the LLM returns a list of strings.
    pass

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    answer: str
    difficulty: str
    explanation: str

class QuizBase(BaseModel):
    url: str
    title: str
    summary: Optional[str] = None
    key_entities: Optional[Dict[str, List[str]]] = None
    sections: Optional[List[str]] = None
    questions: List[QuizQuestion]
    related_topics: Optional[List[str]] = None

class QuizResponse(QuizBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
