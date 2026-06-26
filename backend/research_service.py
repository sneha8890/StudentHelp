from tavily import TavilyClient
import os
client = TavilyClient(
    api_key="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"
#os.getenv("TAVILY_API_KEY")
)

def search_web(query):

    response = client.search(
        query=query,
        max_results=5
    )

    return response.get(
        "results",
        []
    )