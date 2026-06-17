import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.title("📄 Summary")

content = st.session_state.get(
    "content",
    ""
)

if not content:

    st.warning(
        "Load content from Home page first."
    )

    st.stop()

# --------------------------------
# Generate Summary
# --------------------------------

if st.button(
    "Generate Summary"
):

    with st.spinner(
        "Generating summary..."
    ):

        response = requests.post(
            f"{BACKEND_URL}/summarize",
            json={
                "content": content
            }
        )

        st.session_state[
            "summary_result"
        ] = response.json()

# --------------------------------
# Display Results
# --------------------------------

result = st.session_state.get(
    "summary_result"
)

if result:

    st.subheader(
        "📌 Summary"
    )

    for item in result.get(
        "summary",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "📚 Key Concepts"
    )

    for item in result.get(
        "key_concepts",
        []
    ):

        st.markdown(
            f"• {item}"
        )

    st.subheader(
        "🎯 Takeaways"
    )

    for item in result.get(
        "takeaways",
        []
    ):

        st.markdown(
            f"• {item}"
        )