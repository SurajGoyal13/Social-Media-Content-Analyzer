import os
from pathlib import Path

import streamlit as st

from analyzer import analyze_text
from document_parser import extract_pdf_text
from ocr_engine import extract_text_from_image


st.set_page_config(
    page_title="Social Media Content Analyzer",
    page_icon="📊",
    layout="wide"
)


st.markdown(
    """
    <style>
    .metric-card {
        padding: 18px;
        border-radius: 14px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
    }

    .suggestion {
        padding: 12px 16px;
        margin: 8px 0;
        border-radius: 10px;
        background: rgba(99,102,241,0.10);
        border-left: 4px solid #6366f1;
    }

    .small-note {
        color: #9aa4b2;
        font-size: 0.9rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.title("📊 Social Media Content Analyzer")

st.write(
    "Upload a PDF or image containing social media content "
    "and receive an engagement analysis with actionable improvements."
)

st.divider()


platform = st.selectbox(
    "Target Platform",
    [
        "Instagram",
        "LinkedIn",
        "X / Twitter",
        "Facebook",
        "General"
    ]
)


uploaded_file = st.file_uploader(
    "Upload your social media content",
    type=[
        "pdf",
        "png",
        "jpg",
        "jpeg",
        "bmp",
        "tiff",
        "webp"
    ],
    accept_multiple_files=False
)


if uploaded_file:

    file_extension = Path(
        uploaded_file.name
    ).suffix.lower()

    temp_path = Path("uploads") / uploaded_file.name

    temp_path.parent.mkdir(
        exist_ok=True
    )

    with open(temp_path, "wb") as file:
        file.write(
            uploaded_file.getbuffer()
        )

    st.info(
        f"Uploaded: {uploaded_file.name}"
    )

    if st.button(
        "Analyze Content",
        type="primary"
    ):

        with st.spinner(
            "Extracting text and analyzing content..."
        ):

            try:

                if file_extension == ".pdf":

                    pages = extract_pdf_text(
                        temp_path
                    )

                    text = "\n\n".join(
                        page["text"]
                        for page in pages
                        if page["text"].strip()
                    )

                    if not text.strip():

                        st.warning(
                            "No selectable text was found in this PDF. "
                            "Please upload the scanned page as an image "
                            "for OCR analysis."
                        )

                        st.stop()

                    source_type = "PDF"

                else:

                    text = extract_text_from_image(
                        temp_path
                    )

                    source_type = "Image / OCR"

                if not text.strip():

                    st.error(
                        "No readable text could be extracted."
                    )

                    st.stop()

                result = analyze_text(
                    text,
                    platform=platform
                )

                st.success(
                    f"Analysis complete — {source_type}"
                )

                st.subheader(
                    f"{platform} Content Analysis"
                )

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric(
                        "Engagement Score",
                        f'{result["engagement_score"]}/100'
                    )

                with col2:
                    st.metric(
                        "Words",
                        result["word_count"]
                    )

                with col3:
                    st.metric(
                        "Readability",
                        f'{result["readability"]}/100'
                    )

                with col4:
                    st.metric(
                        "Sentiment",
                        result["sentiment"]["label"]
                    )

                st.divider()

                left, right = st.columns(2)

                with left:

                    st.subheader(
                        "🎯 Hook Analysis"
                    )

                    st.metric(
                        "Hook Strength",
                        f'{result["hook"]["strength"]}/100'
                    )

                    st.write(
                        "**Opening:**"
                    )

                    st.write(
                        result["hook"]["text"]
                    )

                    st.subheader(
                        "📢 Call to Action"
                    )

                    if result["cta"]:

                        for cta in result["cta"]:
                            st.write(f"✅ {cta}")

                    else:

                        st.write(
                            "No clear call-to-action detected."
                        )

                with right:

                    st.subheader(
                        "🏷️ Hashtag Analysis"
                    )

                    if result["hashtags"]:

                        st.write(
                            ", ".join(
                                result["hashtags"]
                            )
                        )

                    else:

                        st.write(
                            "No hashtags detected."
                        )

                    st.subheader(
                        "😊 Sentiment"
                    )

                    st.write(
                        f'{result["sentiment"]["label"]} '
                        f'({result["sentiment"]["score"]}/100)'
                    )

                st.divider()

                st.subheader(
                    "💡 Improvement Suggestions"
                )

                for suggestion in result["suggestions"]:

                    st.markdown(
                        f"""
                        <div class="suggestion">
                        {suggestion}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                with st.expander(
                    "View Extracted Text"
                ):

                    st.text_area(
                        "Extracted Content",
                        text,
                        height=300
                    )

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )

            finally:

                if temp_path.exists():
                    try:
                        os.remove(temp_path)
                    except OSError:
                        pass