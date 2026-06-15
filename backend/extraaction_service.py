from pypdf import PdfReader
import trafilatura as tr
from youtube_transcript_api import YouTubeTranscriptApi 
import re

def extract_pdf(pdf_path):
    with open(pdf_path, 'rb') as pdf_file:
        reader = PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            text += "\n"+page.extract_text()
        return text

def extract_url(url):
    downloaded = tr.fetch_url(url)
    text = tr.extract(downloaded)
    return text

import re

from urllib.parse import (
    urlparse,
    parse_qs
)

def get_id(url):

    parsed = urlparse(url)

    if parsed.hostname in [
        "www.youtube.com",
        "youtube.com"
    ]:

        if parsed.path == "/watch":

            return parse_qs(
                parsed.query
            ).get(
                "v",
                [None]
            )[0]

        elif parsed.path.startswith(
            "/shorts/"
        ):

            return (
                parsed.path
                .split("/")[2]
            )

    elif parsed.hostname == "youtu.be":

        return (
            parsed.path
            .lstrip("/")
        )

    return None


def extract_youtube(url):

    video_id = get_id(url)

    if not video_id:

        return None

    try:

        api = YouTubeTranscriptApi()

        transcript = api.fetch(video_id)

        text = " ".join(
            snippet.text
            for snippet in transcript
        )
        return text

    except Exception as e:

        print(
            f"Transcript Error: {e}"
        )

        return None

def extract_text(text):
    return text

