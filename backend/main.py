from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models, schemas, database, services

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="AI Quiz Generator API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for simplicity, or specifies ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    return database.get_db()

@app.post("/api/generate", response_model=schemas.QuizResponse)
def generate_quiz(request: schemas.QuizRequest, db: Session = Depends(database.get_db)):
    # 1. Check if URL already exists
    existing_quiz = db.query(models.Quiz).filter(models.Quiz.url == request.url).first()
    if existing_quiz:
        return existing_quiz

    # 2. Scrape
    try:
        scrape_data = services.scrape_wikipedia(request.url)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # 3. Generate Content
    try:
        current_text = scrape_data['text']
        # If text is empty (failed to scrape meaningful content)
        if not current_text.strip():
             raise HTTPException(status_code=400, detail="Could not extract text from the article.")
             
        generated_data = services.generate_quiz_with_llm(current_text)
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

    # 4. Save to DB
    new_quiz = models.Quiz(
        url=request.url,
        title=scrape_data['title'],
        summary=generated_data.get('summary'),
        key_entities=generated_data.get('key_entities'),
        sections=generated_data.get('sections'),
        questions=generated_data.get('quiz'),
        related_topics=generated_data.get('related_topics')
    )
    db.add(new_quiz)
    db.commit()
    db.refresh(new_quiz)
    
    return new_quiz

@app.get("/api/history", response_model=List[schemas.QuizResponse])
def get_history(db: Session = Depends(database.get_db)):
    # Return all quizzes ordered by creation time
    return db.query(models.Quiz).order_by(models.Quiz.created_at.desc()).all()

@app.get("/api/quiz/{quiz_id}", response_model=schemas.QuizResponse)
def get_quiz_details(quiz_id: int, db: Session = Depends(database.get_db)):
    quiz = db.query(models.Quiz).filter(models.Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz
