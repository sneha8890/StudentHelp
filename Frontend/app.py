import streamlit as st
import requests

st.set_page_config(
    page_title="Student's Help",
    layout="wide"
)

BACKEND_URL = "http://localhost:8000"

st.title("🎓 Student's Help")
st.caption("AI-Powered Learning Assistant")

tab1, tab2, tab3 = st.tabs(
    [
        "📄 Summarize",
        "📝 Exam Prep",
        "🔍 Research"
    ]
)

# --------------------------------------------------
# SUMMARIZE TAB
# --------------------------------------------------

with tab1:

    col1, col2 = st.columns([1, 2])

    with col1:

        st.subheader("Input")

        source = st.radio(
            "Choose Source",
            [
                "PDF",
                "URL",
                "YouTube",
                "Text"
            ]
        )

        extracted_content = ""

        # ---------------- PDF ----------------

        if source == "PDF":

            uploaded_file = st.file_uploader(
                "Upload PDF",
                type=["pdf"]
            )

            if uploaded_file:

                temp_path = f"temp_{uploaded_file.name}"

                with open(
                    temp_path,
                    "wb"
                ) as f:

                    f.write(
                        uploaded_file.getbuffer()
                    )

                if st.button(
                    "Extract PDF"
                ):

                    response = requests.post(
                        f"{BACKEND_URL}/extract/pdf",
                        json={
                            "pdf_path": temp_path
                        }
                    )

                    data = response.json()

                    extracted_content = (
                        data.get(
                            "content",
                            ""
                        )
                    )

                    st.session_state[
                        "content"
                    ] = extracted_content

        # ---------------- URL ----------------

        elif source == "URL":

            url = st.text_input(
                "Enter URL"
            )

            if st.button(
                "Extract URL"
            ):

                response = requests.post(
                    f"{BACKEND_URL}/extract/url",
                    json={
                        "url": url
                    }
                )

                data = response.json()

                extracted_content = (
                    data.get(
                        "content",
                        ""
                    )
                )

                st.session_state[
                    "content"
                ] = extracted_content

        # ---------------- YouTube ----------------

        elif source == "YouTube":

            youtube_url = st.text_input(
                "Enter YouTube URL"
            )

            if st.button(
                "Extract Transcript"
            ):

                response = requests.post(
                    f"{BACKEND_URL}/extract/youtube",
                    json={
                        "url": youtube_url
                    }
                )

                data = response.json()

                if data.get(
                    "success",
                    False
                ):

                    extracted_content = (
                        data.get(
                            "content",
                            ""
                        )
                    )

                    st.session_state[
                        "content"
                    ] = extracted_content

                else:

                    st.warning(
                        data.get(
                            "message",
                            "Transcript unavailable"
                        )
                    )

        # ---------------- Text ----------------

        else:

            text = st.text_area(
                "Paste Text",
                height=250
            )

            if st.button(
                "Use Text"
            ):

                response = requests.post(
                    f"{BACKEND_URL}/extract/text",
                    json={
                        "text": text
                    }
                )

                data = response.json()

                extracted_content = (
                    data.get(
                        "content",
                        ""
                    )
                )

                st.session_state[
                    "content"
                ] = extracted_content

        st.divider()

        if st.button(
            "Generate Summary"
        ):

            if (
                "content"
                not in st.session_state
            ):

                st.warning(
                    "Please extract content first."
                )

            else:

                with st.spinner(
                    "Generating summary..."
                ):

                    response = requests.post(
                        f"{BACKEND_URL}/summarize",
                        json={
                            "content":
                            st.session_state[
                                "content"
                            ]
                        }
                    )

                    st.session_state[
                        "summary_result"
                    ] = response.json()

    # --------------------------------------------------
    # OUTPUT PANEL
    # --------------------------------------------------

    with col2:

        st.subheader(
            "Output"
        )

        content = st.session_state.get(
            "content",
            ""
        )

        if content:

            with st.expander(
                "View Extracted Content"
            ):

                st.write(content)

        result = st.session_state.get(
            "summary_result"
        )

        if result:

            st.subheader(
                "📌 Summary"
            )

            for point in result.get(
                "summary",
                []
            ):

                st.markdown(
                    f"• {point}"
                )

            st.subheader(
                "📚 Key Concepts"
            )

            for concept in result.get(
                "key_concepts",
                []
            ):

                st.markdown(
                    f"• {concept}"
                )

            st.subheader(
                "🎯 Takeaways"
            )

            for takeaway in result.get(
                "takeaways",
                []
            ):

                st.markdown(
                    f"• {takeaway}"
                )

# --------------------------------------------------
# EXAM PREP
# --------------------------------------------------

with tab2:

    st.info(
        "Coming on Day 3 🚀"
    )

# --------------------------------------------------
# RESEARCH
# --------------------------------------------------

with tab3:

    st.info(
        "Coming on Day 4 🚀"
    )