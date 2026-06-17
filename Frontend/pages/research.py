import streamlit as st

st.title("🔍 Research Agent")

content = st.session_state.get(
"content",
""
)

if not content:

    st.warning(
        "Load content first."
    )

    st.stop()

st.info(
    "Research Agent will be implemented on Day 4."
)
