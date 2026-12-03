"""
CargoLink Logistics – Voice Note Assistant
Final hand-over package (Task 5)
"""

import streamlit as st
from pathlib import Path

from transcription import process_uploaded_audio, LOG_FILE, TEMP_DIR

st.set_page_config(
    page_title="CargoLink Voice Note Assistant",
    page_icon="🚛",
    layout="wide",
)

st.title("🚛 CargoLink Voice Note Assistant")
st.caption("Secure end-to-end pipeline – transcription → actions → confirmation")

tab1, tab2 = st.tabs(["🎙️ Transcribe Voice Note", "ℹ️ About & Hand-over"])

with tab1:
    st.markdown(
        """
        Upload a short voice note from a driver or coordinator.
        The app transcribes it locally with OpenAI Whisper.
        """
    )

    uploaded_file = st.file_uploader(
        "Upload voice note (.wav, .mp3, .m4a, .ogg, .flac, .webm)",
        type=["wav", "mp3", "m4a", "ogg", "flac", "webm"],
        help="File is stored temporarily and deleted after transcription.",
    )

    if uploaded_file is not None:
        st.audio(uploaded_file)

        language = st.selectbox(
            "Language (optional)",
            options=[None, "en", "es", "fr", "de", "ur", "hi", "ar"],
            format_func=lambda x: "Auto-detect" if x is None else x,
        )

        if st.button("Transcribe", type="primary"):
            with st.spinner("Transcribing with Whisper…"):
                try:
                    transcript, meta = process_uploaded_audio(
                        uploaded_file, language=language
                    )
                    st.success("Transcription complete")
                    st.subheader("Raw Transcript")
                    st.text_area(
                        "Transcript",
                        value=transcript or "(empty)",
                        height=200,
                        label_visibility="collapsed",
                    )
                    with st.expander("Metadata"):
                        st.json(meta)
                except Exception as e:
                    st.error(f"Transcription failed: {e}")
                    st.info("Check logs/transcription.log for details.")

with tab2:
    st.markdown(
        """
        ### CargoLink Voice Note Assistant – Hand-over

        This application converts logistics voice notes into actionable tasks.

        **Pipeline**
        1. Speech-to-text (local Whisper)
        2. LLM action extraction (function calling)
        3. Human confirmation UI
        4. Accuracy evaluation (WER dashboard)
        5. Secure CI/CD deployment (this package)

        See the full **README.md** for architecture, security checklist,
        cost estimates, limitations, and deployment instructions.
        """
    )

st.markdown("---")
st.caption(
    f"Temp dir: `{TEMP_DIR}` · Log file: `{LOG_FILE}` · "
    "Audio files are deleted immediately after processing."
)
