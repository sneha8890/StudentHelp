import streamlit as st
import requests

BACKEND_URL = (
    "http://localhost:8000"
)

st.title(
    "🔍 Research Agent"
)

query = st.text_input(
    "What do you want to research?"
)

if st.button(
    "Start Research"
):

    if not query:

        st.warning(
            "Enter a topic."
        )

    else:

        with st.spinner(
            "Researching..."
        ):

            response = requests.post(
                f"{BACKEND_URL}/research",
                json={
                    "query": query
                }
            )

            st.session_state[
                "research"
            ] = response.json()

result = st.session_state.get(
    "research"
)

if result:

    st.divider()

    st.subheader(
        "📌 Executive Summary"
    )

    for item in result.get(
        "summary",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "🔍 Key Findings"
    )

    for item in result.get(
        "findings",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "📚 Important Concepts"
    )

    for item in result.get(
        "concepts",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "🚀 Future Directions"
    )

    for item in result.get(
        "future",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "🔗 Sources"
    )

    for source in result.get(
        "sources",
        []
    ):

        st.markdown(
            f"- {source}"
        )