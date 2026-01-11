# AI Quiz Generator

A full-stack application that generates quizzes from Wikipedia articles using Google Gemini.

## Features
- **Generate Quiz**: Enter a Wikipedia URL to get a 5-10 question quiz.
- **AI Powered**: Uses Gemini 1.5 Flash to extract key info and generate questions.
- **History**: Saves generated quizzes to a PostgreSQL database for later review.
- **Topics**: Suggests related reading topics.

## Tech Stack
- **Backend**: Python, FastAPI, SQLAlchemy, PostgreSQL, LangChain
- **Frontend**: React, Vite, Axios
- **LLM**: Google Gemini (via LangChain)

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL
- Google Gemini API Key

### Backend Setup
1. Navigate to `backend/`:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment:
   - Create a `.env` file in `backend/`
   - Add:
     ```
     DATABASE_URL=postgresql://user:password@localhost:5432/quiz_db
     GOOGLE_API_KEY=your_gemini_key
     ```
5. Run the server:
   ```bash
   uvicorn main:app --reload
   ```
   Server runs at `http://localhost:8000`.

### Frontend Setup
1. Navigate to `frontend/`:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   npm install axios react-router-dom
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   App runs at `http://localhost:5173`.

## Testing
1. Open the frontend URL.
2. Paste a Wikipedia URL (e.g., `https://en.wikipedia.org/wiki/Isaac_Newton`).
3. Click "Generate Quiz".
4. View the results.
5. Go to the "History" tab to see past quizzes.
