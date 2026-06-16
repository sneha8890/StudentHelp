import os
import json
import google.generativeai as genai

genai.configure(
    api_key=os.getenv(
        "GEMINI_API_KEY"
    )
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