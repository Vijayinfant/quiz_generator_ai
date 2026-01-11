from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from database import Base

class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, nullable=False)
    summary = Column(Text, nullable=True)
    
    # Storing structured data as JSON
    key_entities = Column(JSON, nullable=True)  # {people: [], organizations: [], locations: []}
    sections = Column(JSON, nullable=True)      # ["Section 1", "Section 2"]
    questions = Column(JSON, nullable=False)    # List of question objects
    related_topics = Column(JSON, nullable=True) # List of strings
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
