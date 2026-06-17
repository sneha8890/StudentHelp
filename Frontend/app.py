import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Student's Help",
    layout="wide"
)

st.title("🎓 Student's Help")
st.caption("Upload once. Learn everywhere.")

# Initialize session state
if "content" not in st.session_state:
    st.session_state["content"] = ""

st.subheader("📥 Content Source")

source = st.radio(
    "Choose Source",
    [
        "PDF",
        "URL",
        "YouTube",
        "Text"
    ]
)

# ---------------- PDF ----------------

if source == "PDF":

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file:

        temp_path = f"temp_{uploaded_file.name}"

        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        if st.button("Extract PDF"):

            response = requests.post(
                f"{BACKEND_URL}/extract/pdf",
                json={
                    "pdf_path": temp_path
                }
            )

            data = response.json()

            st.session_state["content"] = data.get(
                "content",
                ""
            )

# ---------------- URL ----------------

elif source == "URL":

    url = st.text_input(
        "Enter URL"
    )

    if st.button("Extract URL"):

        response = requests.post(
            f"{BACKEND_URL}/extract/url",
            json={
                "url": url
            }
        )

        data = response.json()

        st.session_state["content"] = data.get(
            "content",
            ""
        )

# ---------------- YOUTUBE ----------------

elif source == "YouTube":

    url = st.text_input(
        "Enter YouTube URL"
    )

    if st.button("Extract Transcript"):

        response = requests.post(
            f"{BACKEND_URL}/extract/youtube",
            json={
                "url": url
            }
        )

        data = response.json()

        if data.get("success", False):

            st.session_state["content"] = data.get(
                "content",
                ""
            )

        else:

            st.warning(
                data.get(
                    "message",
                    "Transcript unavailable"
                )
            )

# ---------------- TEXT ----------------

elif source == "Text":

    text = st.text_area(
        "Paste Text",
        height=300
    )

    if st.button("Use Text"):

        st.session_state["content"] = text

# ---------------- CONTENT PREVIEW ----------------

st.divider()

if st.session_state["content"]:

    st.success("✅ Content Loaded")

    st.subheader("Preview")

    with st.expander("View Content"):

        st.write(
            st.session_state["content"][:5000]
        )

else:

    st.info(
        "Upload content to continue."
    )