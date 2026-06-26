import os
import json
import google.generativeai as genai

genai.configure(
    api_key=#os.getenv(
        #"GEMINI_API_KEY"
        "AQ.Ab8RN6Kw4SmbyvvBqzToLzFt_PBQmI2HyP8pXQ_nGXL5kC1Nag"
    #)
    
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def summarize_content(content):

    prompt = f"""
    You are an expert educational assistant.

    Analyze the study material below.

    Return ONLY valid JSON.

    {{
        "summary": [
            "point1",
            "point2",
            "point3",
            "point4",
            "point5"
        ],
        "key_concepts": [
            "concept1",
            "concept2",
            "concept3",
            "concept4",
            "concept5"
        ],
        "takeaways": [
            "takeaway1",
            "takeaway2",
            "takeaway3"
        ]
    }}

    Rules:

    1. Summary
       - Exactly 5 points
       - Concise
       - Cover important information

    2. Key Concepts
       - Exactly 5 concepts
       - Important terms/topics

    3. Takeaways
       - Exactly 3 learning takeaways

    Study Material:

    {content[:30000]}
    """

    response = model.generate_content(
        prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = (
            text
            .replace(
                "```json",
                ""
            )
            .replace(
                "```",
                ""
            )
            .strip()
        )

    try:

        return json.loads(text)

    except Exception as e:

        print(
            "JSON Parse Error:",
            e
        )

        print(text)

        return {
            "summary": [],
            "key_concepts": [],
            "takeaways": []
        }
    
def generate_mcq(content, num_questions=5):

    prompt = f"""
    You are an expert educational assistant.

    Analyze the study material below.

    Generate {num_questions} multiple-choice questions based on the content.

    Each question should have 4 options (A, B, C, D) and only one correct answer.

    Return ONLY valid JSON in the following format:

    {{ "mcqs": [
        {{
            "question": "Question text",
            "options": {{
                "A": "Option A",
                "B": "Option B",
                "C": "Option C",
                "D": "Option D"
            }},
            "answer": "Correct option (A/B/C/D)"
        }},
        ...
        ]
    }}

    Study Material:

    {content[:10000]}
    """

    response = model.generate_content(
        prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = (
            text
            .replace(
                "```json",
                ""
            )
            .replace(
                "```",
                ""
            )
            .strip()
        )

    try:

        return json.loads(text)

    except Exception as e:

        print(
            "JSON Parse Error:",
            e
        )

        print(text)

        return []
    
def generate_subjective_questions(content, num_questions=5):

    prompt = f"""
    You are an expert educational assistant.

    Analyze the study material below.

    Generate {num_questions} subjective questions based on the content.

    Each question should be open-ended and encourage critical thinking.

    Return ONLY valid JSON in the following format:

    {{ 
        "subjective": [
            "Question 1",
            "Question 2",
            "Question 3",
            "Question 4",
            "Question 5"
        ]
    }}

    Study Material:

    {content[:10000]}
    """

    response = model.generate_content(
        prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = (
            text
            .replace(
                "```json",
                ""
            )
            .replace(
                "```",
                ""
            )
            .strip()
        )

    try:

        return json.loads(text)

    except Exception as e:

        print(
            "JSON Parse Error:",
            e
        )

        print(text)

        return []

def research_topic(
    query,
    search_results
):

    context = ""

    sources = []

    for result in search_results:

        context += f"""
        Title:
        {result.get("title", "")}

        Content:
        {result.get("content", "")}

        URL:
        {result.get("url", "")}

        ------------------
        """

        sources.append(
            result.get(
                "url",
                ""
            )
        )

    prompt = f"""
    You are an expert research analyst.

    Research Topic:

    {query}

    Search Results:

    {context}

    Return ONLY valid JSON.

    {{
        "summary": [
            "point1",
            "point2",
            "point3",
            "point4",
            "point5"
        ],
        "findings": [
            "finding1",
            "finding2",
            "finding3",
            "finding4",
            "finding5"
        ],
        "concepts": [
            "concept1",
            "concept2",
            "concept3",
            "concept4",
            "concept5"
        ],
        "future": [
            "future1",
            "future2",
            "future3"
        ]
    }}
    """

    response = model.generate_content(
        prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):

        text = (
            text
            .replace(
                "```json",
                ""
            )
            .replace(
                "```",
                ""
            )
            .strip()
        )

    try:

        result = json.loads(text)

        result["sources"] = sources

        return result

    except Exception as e:

        print(
            "Research Parse Error:",
            e
        )

        return {
            "summary": [],
            "findings": [],
            "concepts": [],
            "future": [],
            "sources": sources
        }