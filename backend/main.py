from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from backend.extraaction_service import (
    extract_url, 
    extract_pdf, 
    extract_youtube, 
    extract_text
)


app = FastAPI()

from pydantic import BaseModel

class YoutubeRequest(BaseModel):
    url: str

@app.post("/extract/url")
def extract_url_content(url: str):
    return extract_url(url)

@app.post("/extract/pdf")
def extract_pdf_content(pdf_path: str):
    return extract_pdf(pdf_path)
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
        "success": True,
        "content": content
    }

@app.post("/extract/text")
def extract_text_content(text: str):
    return extract_text(text)