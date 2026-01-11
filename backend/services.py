import requests
from bs4 import BeautifulSoup
import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List, Dict

# Define Pydantic models for LangChain Output Parser
class QuizOption(BaseModel):
    pass 

class Question(BaseModel):
    question: str = Field(description="The question text")
    options: List[str] = Field(description="A list of 4 options (A-D)")
    answer: str = Field(description="The correct answer matching one of the options")
    difficulty: str = Field(description="Difficulty level: easy, medium, or hard")
    explanation: str = Field(description="Short explanation of why the answer is correct")

class QuizData(BaseModel):
    summary: str = Field(description="A concise summary of the article")
    key_entities: Dict[str, List[str]] = Field(description="Dictionary of key entities: people, organizations, locations")
    sections: List[str] = Field(description="List of main section headings found in the text")
    quiz: List[Question] = Field(description="List of 5-10 quiz questions")
    related_topics: List[str] = Field(description="List of 3-5 related Wikipedia topics for further reading")

def scrape_wikipedia(url: str) -> dict:
    """
    Scrapes the title and content from a Wikipedia article.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Get Title
        title_tag = soup.find('h1', {'id': 'firstHeading'})
        title = title_tag.text.strip() if title_tag else "Unknown Title"
        
        # Get Content (paragraphs from the main content area)
        content_div = soup.find('div', {'id': 'mw-content-text'})
        paragraphs = content_div.find_all('p')
        
        # Concatenate text, but limit to avoid token limits if necessary (though Gemini 1.5 is generous)
        # We'll take the first ~15 paragraphs which usually contains the core info + some sections
        text_content = ""
        for p in paragraphs[:20]: 
            text_content += p.get_text() + "\n"
            
        return {
            "title": title,
            "text": text_content
        }
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        raise ValueError(f"Failed to scrape URL: {e}")

def generate_quiz_with_llm(text: str) -> dict:
    """
    Generates a quiz using Google Gemini via LangChain.
    """
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not set")

    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=api_key, temperature=0.3)
    
    parser = JsonOutputParser(pydantic_object=QuizData)
    
    prompt = PromptTemplate(
        template="""
        You are an expert educational assistant. Your task is to generate a quiz based on the provided text from a Wikipedia article.
        
        Analyze the following text and generate:
        1. A concise summary (2-3 sentences).
        2. Key entities (people, organizations, locations).
        3. A list of main sections covered in the text.
        4. A quiz with 5-10 multiple-choice questions. Each question must have:
           - Question text
           - 4 distinct options
           - The correct answer (must be verbatim from the options)
           - Difficulty (easy, medium, hard)
           - A short explanation
        5. A list of related topics.

        Text Content:
        {text}

        {format_instructions}
        """,
        input_variables=["text"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
    )
    
    chain = prompt | llm | parser
    
    try:
        result = chain.invoke({"text": text})
        return result
    except Exception as e:
        print(f"Error generating quiz: {e}")
        raise ValueError(f"Failed to generate quiz: {e}")
