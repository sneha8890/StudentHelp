from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from extraaction_service import (
    extract_url, 
    extract_pdf, 
    extract_youtube, 
    extract_text
)

from gemini_services import (
    summarize_content,
    generate_mcq,
    generate_subjective_questions,
    research_topic
)
import os
print(os.listdir())
from research_service import (search_web)

app = FastAPI()

from pydantic import BaseModel

class YoutubeRequest(BaseModel):
    url: str

class URLRequest(BaseModel):
    url: str

class TextRequest(BaseModel):
    text: str

class PDFRequest(BaseModel):
    pdf_path: str

class YoutubeRequest(BaseModel):
    url: str

class SummaryRequest(BaseModel):
    content: str

class ExamRequest(BaseModel):
    content: str

class ResearchRequest(BaseModel):
    query: str

@app.post("/extract/url")
def extract_url_content(request: URLRequest):
    return {"content": extract_url(request.url)}

@app.post("/extract/pdf")
def extract_pdf_content(request: PDFRequest):
    return {"content": extract_pdf(request.pdf_path)}

@app.post("/extract/youtube")
def extract_youtube_content(
    request: YoutubeRequest
):

    content = extract_youtube(
        request.url
    )

    if not content:

        return {
            "success": False,
            "message":
            "Transcript not available"
        }

    return {
        "content": content,
    }

@app.post("/extract/text")
def extract_text_content(request: TextRequest):
    return {"content": extract_text(request.text)}

@app.post("/summarize")
def summarize(request: SummaryRequest):

    summary = summarize_content(request.content)

    return summary

@app.post("/mcq")
def mcq(request: ExamRequest):

    mcq = generate_mcq(request.content)

    return  mcq

@app.post("/subjective")
def subjective(request: ExamRequest):

    questions = generate_subjective_questions(request.content)

    return questions

@app.post("/research")
def research(
    request: ResearchRequest
):

    search_results = search_web(
        request.query
    )

    report = research_topic(
        request.query,
        search_results
    )

    return report