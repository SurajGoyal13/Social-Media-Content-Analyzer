import os
from pathlib import Path

import streamlit as st

from analyzer import analyze_text
from document_parser import extract_pdf_text
from ocr_engine import extract_text_from_image


st.set_page_config(
    page_title="Social Media Content Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================
# CUSTOM UI
# =========================

st.markdown(
    """
    <style>

    .stApp {
        background:
            radial-gradient(
                circle at top right,
                rgba(99, 102, 241, 0.14),
                transparent 35%
            ),
            radial-gradient(
                circle at bottom left,
                rgba(14, 165, 233, 0.10),
                transparent 30%
            );
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -1px;
        margin-bottom: 5px;
    }

    .hero-subtitle {
        color: #9ca3af;
        font-size: 1.05rem;
        margin-bottom: 20px;
    }

    .suggestion {
        padding: 14px 16px;
        margin: 10px 0;
        border-radius: 12px;
        background: rgba(99, 102, 241, 0.09);
        border: 1px solid rgba(99, 102, 241, 0.18);
    }

    .tag {
        display: inline-block;
        padding: 5px 10px;
        margin: 4px 4px 4px 0;
        border-radius: 999px;
        background: rgba(99, 102, 241, 0.15);
        color: #c7d2fe;
        font-size: 0.85rem;
    }

    .info-box {
        padding: 12px 15px;
        border-radius: 10px;
        background: rgba(14, 165, 233, 0.08);
        border: 1px solid rgba(14, 165, 233, 0.16);
        color: #cbd5e1;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================
# HEADER
# =========================

st.markdown(
    """
    <div class="hero-title">
        📊 Social Media Content Analyzer
    </div>

    <div class="hero-subtitle">
        Extract content from PDFs and images, evaluate engagement quality,
        and get actionable platform-specific recommendations.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.header("⚙️ Analysis Settings")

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

    st.divider()

    st.markdown(
        """
        **Supported inputs**

        📄 PDF

        🖼️ PNG / JPG / JPEG

        🖼️ BMP / TIFF / WEBP
        """
    )

    st.divider()

    st.caption(
        "PDF text is extracted with PyMuPDF. "
        "Images are processed using Tesseract OCR."
    )


# =========================
# UPLOAD
# =========================

st.subheader("📤 Upload Content")

uploaded_file = st.file_uploader(
    "Drop your social media document here or browse your computer",
    type=[
        "pdf",
        "png",
        "jpg",
        "jpeg",
        "bmp",
        "tiff",
        "webp"
    ],
    accept_multiple_files=False,
    help="Upload one PDF or image containing your social-media post."
)


if uploaded_file:

    file_extension = Path(
        uploaded_file.name
    ).suffix.lower()

    temp_path = Path(
        "uploads"
    ) / uploaded_file.name

    temp_path.parent.mkdir(
        exist_ok=True
    )

    with open(
        temp_path,
        "wb"
    ) as file:

        file.write(
            uploaded_file.getbuffer()
        )

    file_size_kb = uploaded_file.size / 1024

    st.markdown(
        f"""
        <div class="info-box">
            <strong>{uploaded_file.name}</strong>
            &nbsp; • &nbsp;
            {file_size_kb:.1f} KB
            &nbsp; • &nbsp;
            {file_extension.upper().replace(".", "")}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # NORMAL-SIZED BUTTON
    analyze_clicked = st.button(
        "🚀 Analyze Content",
        type="primary"
    )


    # =========================
    # ANALYSIS
    # =========================

    if analyze_clicked:

        with st.spinner(
            "Analyzing your content..."
        ):

            try:

                # -------------------------
                # PDF
                # -------------------------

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

                        st.error(
                            "No selectable text was found in this PDF. "
                            "Please upload the scanned page as an image "
                            "for OCR analysis."
                        )

                        st.stop()

                    source_type = "PDF"


                # -------------------------
                # IMAGE / OCR
                # -------------------------

                else:

                    text = extract_text_from_image(
                        temp_path
                    )

                    if not text.strip():

                        st.error(
                            "No readable text was detected in the image. "
                            "Try a clearer or higher-resolution image."
                        )

                        st.stop()

                    source_type = "Image / OCR"


                # -------------------------
                # ANALYZE
                # -------------------------

                result = analyze_text(
                    text,
                    platform=platform
                )


                # =========================
                # SUCCESS
                # =========================

                st.success(
                    f"Analysis complete • {source_type}"
                )


                st.divider()


                # =========================
                # OVERVIEW
                # =========================

                st.subheader(
                    f"📈 {platform} Content Analysis"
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


                # =========================
                # ANALYSIS DETAILS
                # =========================

                left, right = st.columns(2)


                # -------------------------
                # LEFT
                # -------------------------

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

                    if result["hook"]["text"]:

                        st.info(
                            result["hook"]["text"]
                        )

                    else:

                        st.warning(
                            "No opening detected."
                        )


                    st.subheader(
                        "📢 Call to Action"
                    )

                    if result["cta"]:

                        for cta in result["cta"]:

                            st.markdown(
                                f"✅ **{cta.title()}**"
                            )

                    else:

                        st.warning(
                            "No clear call-to-action detected."
                        )


                # -------------------------
                # RIGHT
                # -------------------------

                with right:

                    st.subheader(
                        "🏷️ Hashtag Analysis"
                    )

                    if result["hashtags"]:

                        tags = "".join(
                            f'<span class="tag">{tag}</span>'
                            for tag in result["hashtags"]
                        )

                        st.markdown(
                            tags,
                            unsafe_allow_html=True
                        )

                    else:

                        st.warning(
                            "No hashtags detected."
                        )


                    st.subheader(
                        "😊 Sentiment"
                    )

                    st.write(
                        f'{result["sentiment"]["label"]} '
                        f'— {result["sentiment"]["score"]}/100'
                    )


                    st.subheader(
                        "📊 Content Stats"
                    )

                    st.write(
                        f'**Sentences:** {result["sentence_count"]}'
                    )

                    st.write(
                        f'**Mentions:** {len(result["mentions"])}'
                    )


                st.divider()


                # =========================
                # SUGGESTIONS
                # =========================

                st.subheader(
                    "💡 Improvement Suggestions"
                )

                if result["suggestions"]:

                    for index, suggestion in enumerate(
                        result["suggestions"],
                        start=1
                    ):

                        st.markdown(
                            f"""
                            <div class="suggestion">
                                <strong>{index}.</strong>
                                {suggestion}
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                else:

                    st.success(
                        "No major improvement issues detected."
                    )


                st.divider()


                # =========================
                # EXTRACTED TEXT
                # =========================

                with st.expander(
                    "📄 View Extracted Text"
                ):

                    st.text_area(
                        "Extracted Content",
                        text,
                        height=320
                    )


            except Exception as error:

                st.error(
                    f"Something went wrong while processing the file: {error}"
                )

            finally:

                if temp_path.exists():

                    try:
                        os.remove(temp_path)

                    except OSError:
                        pass


else:

    st.markdown(
        """
        <div class="info-box">
            👋 Upload a PDF or image above to begin.
            Choose a target platform from the sidebar
            for platform-specific recommendations.
        </div>
        """,
        unsafe_allow_html=True
    )