import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.title("📝 Exam Preparation")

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
# ACTION BUTTONS
# --------------------------------

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "Generate MCQs"
    ):

        with st.spinner(
            "Generating MCQs..."
        ):

            response = requests.post(
                f"{BACKEND_URL}/mcq",
                json={
                    "content": content
                }
            )

            st.session_state[
                "mcqs"
            ] = response.json()

with col2:

    if st.button(
        "Generate Subjective Questions"
    ):

        with st.spinner(
            "Generating Questions..."
        ):

            response = requests.post(
                f"{BACKEND_URL}/subjective",
                json={
                    "content": content
                }
            )

            st.session_state[
                "subjective"
            ] = response.json()

# ==================================
# MCQ SECTION
# ==================================

mcq_result = st.session_state.get(
    "mcqs"
)

if mcq_result:

    st.divider()

    st.subheader(
        "🎯 MCQ Quiz"
    )

    mcqs = mcq_result.get(
        "mcqs",
        []
    )

    for idx, mcq in enumerate(
        mcqs
    ):

        st.markdown(
            f"### Q{idx + 1}. {mcq['question']}"
        )

        options = mcq.get(
            "options",
            {}
        )

        selected = st.radio(
            "Choose an answer",
            list(options.keys()),
            format_func=lambda x:
                f"{x}. {options[x]}",
            key=f"mcq_{idx}"
        )

        if st.button(
            f"Check Answer {idx + 1}",
            key=f"check_{idx}"
        ):

            if (
                selected.strip()
                ==
                mcq["answer"].strip()
            ):

                st.success(
                    "✅ Correct"
                )

            else:

                st.error(
                    f"❌ Correct Answer: "
                    f"{mcq['answer']} - "
                    f"{options[mcq['answer']]}"
                )

# ==================================
# SUBJECTIVE QUESTIONS
# ==================================

subjective_result = st.session_state.get(
    "subjective"
)

if subjective_result:

    st.divider()

    st.subheader(
        "✍️ Subjective Questions"
    )

    questions = subjective_result.get(
        "subjective",
        []
    )

    for idx, question in enumerate(
        questions
    ):

        st.markdown(
            f"**{idx + 1}.** {question}"
        )