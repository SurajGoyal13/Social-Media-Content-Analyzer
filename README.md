# 📊 Social Media Content Analyzer

An intelligent document-based application that analyzes **social media content from PDFs and images**, evaluates content characteristics using rule-based analysis, and generates **platform-specific engagement insights and actionable recommendations**.

The application combines document text extraction, OCR for images, content analysis, and platform-aware scoring into an interactive Streamlit interface.

## 🚀 Live Demo

👉 [**Try the Social Media Content Analyzer**](https://social-media-content-analyzer-13.streamlit.app/)

---

## ✨ Key Features

### 📄 Document & Image Processing

- Upload PDF documents or images
- Drag-and-drop and file picker support
- PDF text extraction using PyMuPDF
- OCR-based text extraction from images using Tesseract
- Extracted-text preview
- Support for common image formats including PNG, JPG, JPEG, BMP, TIFF, and WEBP

### 🔍 Rule-Based Content Analysis

- Hook strength analysis
- Sentiment analysis
- Hashtag analysis
- Call-to-action detection
- Readability analysis
- Content-quality signals
- Platform-specific engagement scoring
- Actionable recommendations

### 📱 Platform-Aware Analysis

Supports:

- Instagram
- LinkedIn
- X / Twitter
- Facebook
- General social media content

The selected platform influences the scoring methodology and recommendations generated for the analyzed content.

### 📈 Engagement Insights

- Engagement score out of 100
- Platform-specific scoring
- Actionable recommendations
- Loading feedback during analysis
- Error handling for unreadable or unsupported content
- Extracted-content preview

---

## 🔄 Application Workflow

```text
                 PDF / Image Upload
                         │
                         ▼
                  File Type Handling
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
          Digital PDF              Image
              │                     │
              ▼                     ▼
         PyMuPDF               Tesseract OCR
              │                     │
              └──────────┬──────────┘
                         ▼
                   Extracted Text
                         │
                         ▼
                  Text Preprocessing
                         │
                         ▼
               Rule-Based Content Analysis
                         │
        ┌────────────────┼────────────────┐
        ▼                ▼                ▼
      Hook            Sentiment       Hashtags
     Analysis         Analysis        Analysis
        │                │                │
        └────────────────┼────────────────┘
                         ▼
                 CTA + Readability
                     Analysis
                         │
                         ▼
               Platform-Specific Scoring
                         │
                         ▼
               Engagement Score / 100
                         │
                         ▼
              Actionable Recommendations
```

---

## 🧠 How It Works

The application processes uploaded content according to its format:

- **PDFs** are processed using **PyMuPDF** to extract available text.
- **Images** are processed using **Tesseract OCR** to extract text.
- Extracted text is cleaned and passed to the content-analysis pipeline.
- The analyzer evaluates multiple content characteristics, including hooks, sentiment, hashtags, calls to action, and readability.
- The selected social media platform determines the scoring methodology and recommendations.
- The resulting analysis is presented through the Streamlit interface.

This creates a complete pipeline from:

**raw document/image → text extraction → content analysis → platform-specific scoring → recommendations**

> Scanned PDFs without selectable text should be uploaded as images for OCR-based analysis.

---

## 📊 Analysis Performed

The application evaluates content using multiple signals:

| Analysis | Purpose |
|----------|---------|
| **Hook Strength** | Evaluates the presence and strength of attention-grabbing opening content |
| **Sentiment** | Determines the overall sentiment using rule-based analysis |
| **Hashtag Analysis** | Evaluates hashtag usage and patterns |
| **CTA Detection** | Detects calls to action within the content |
| **Readability** | Evaluates how easy the extracted text is to read |
| **Engagement Scoring** | Combines analyzed signals into an engagement score |
| **Platform Analysis** | Applies platform-specific scoring and recommendations |

The resulting signals are combined to produce a **platform-specific engagement score out of 100** along with actionable recommendations.

---

## 📐 Scoring Methodology

The application uses **platform-specific rule-based scoring**.

Different social media platforms can place different importance on content characteristics such as:

- Hook strength
- Sentiment
- Hashtag usage
- Call-to-action presence
- Readability

The selected platform determines the scoring logic applied to the analyzed content.

The resulting score is an **analytical indicator based on predefined rules**, not a prediction of actual social-media performance.

---

## 🛠️ Technology Stack

### Core

- **Python**
- **Streamlit**

### Document & Image Processing

- **PyMuPDF**
- **Pytesseract**
- **Tesseract OCR**
- **Pillow**

### Text Analysis

- **Regular Expressions**
- Rule-based text analysis
- Platform-specific scoring logic

### Additional Libraries

The project also uses the dependencies defined in `requirements.txt` for text processing and application functionality.

---

## 📁 Project Structure

```text
Social-Media-Content-Analyzer/
│
├── app.py                 # Streamlit application and user interface
├── analyzer.py            # Content analysis and scoring logic
├── document_parser.py     # PDF/document text extraction
├── ocr_engine.py          # OCR processing for image-based content
├── requirements.txt       # Python dependencies
├── packages.txt           # System dependencies for deployment
├── APPROACH.md            # Technical approach and design details
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/SurajGoyal13/Social-Media-Content-Analyzer.git
cd Social-Media-Content-Analyzer
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

Tesseract OCR is required for image-based text extraction.

For Streamlit deployment, the required system dependency is provided through:

```text
packages.txt
```

For local development, install Tesseract OCR for your operating system and ensure it is available to the application.

> The application may use a local Tesseract installation when running outside the deployment environment.

### 4. Run the Application

```bash
streamlit run app.py
```

The application will then be available through the local Streamlit server.

---

## ▶️ Usage

1. Select the target social media platform.
2. Upload a PDF or supported image.
3. Click **Analyze Content**.
4. Review the extracted text.
5. Review the content-analysis results.
6. Examine the engagement score.
7. Review the platform-specific recommendations.

---

## 🎯 Project Objective

The goal of this project is to demonstrate how unstructured content from real-world documents and images can be transformed into **structured content insights and actionable recommendations**.

It combines:

- Document processing
- Image OCR
- Text preprocessing
- Rule-based content analysis
- Scoring systems
- Platform-specific recommendation logic
- Interactive web application development

---

## 🔮 Future Improvements

- 🤖 Semantic analysis using NLP or embeddings
- 🧠 LLM-assisted content recommendations
- 📊 Historical content comparison
- 📈 Content-performance tracking
- 🎯 More personalized recommendations
- 📱 Support for additional social platforms
- 🖼️ Improved OCR for complex layouts
- 📑 Support for additional document formats
- 📊 Analytics dashboard for multiple content items

---

## ⚠️ Limitations

The current version primarily uses **rule-based content analysis and predefined scoring logic**.

Therefore, the system may not fully understand:

- Context-dependent language
- Sarcasm or nuanced sentiment
- Industry-specific terminology
- Complex visual layouts
- Semantic relationships between concepts

The system analyzes **extracted text rather than the visual design or meaning of the original image itself**.

The generated engagement score should therefore be treated as an **analytical indicator rather than a prediction of actual social-media performance**.

---

## 📌 Technical Notes

- PyMuPDF is used for extracting text from PDFs.
- Tesseract OCR is used for extracting text from images.
- Scanned PDFs without selectable text should be provided as images for OCR analysis.
- The application uses platform-specific scoring logic.
- Content analysis is performed on extracted text.
- The application is deployed using Streamlit.
- Local OCR availability depends on the Tesseract installation in the execution environment.

---

## 👨‍💻 Author

**Suraj Goyal**

Computer Science Student · Python · AI/ML · Web Development · DSA

---

⭐ **Explore the project, try the live demo, and feel free to star the repository if you find it useful.**
