# 📊 Social Media Content Analyzer

An intelligent document-based application that analyzes **social media content from PDFs and images**, evaluates content quality, and generates **platform-specific engagement insights and actionable recommendations**.

The application combines document text extraction, OCR, content analysis, and platform-aware scoring into an interactive Streamlit interface.

## 🚀 Live Demo

👉 **[Try the Social Media Content Analyzer](https://social-media-content-analyzer-13.streamlit.app/)**

---

## ✨ Key Features

### 📄 Document & Image Processing

* Upload PDF documents or images
* Drag-and-drop and file picker support
* Automatic file-type detection
* Text extraction from digital PDFs
* OCR-based extraction from scanned PDFs and images
* Extracted-text preview

### 🔍 Content Analysis

* Hook strength analysis
* Sentiment analysis
* Hashtag analysis
* Call-to-action detection
* Readability analysis
* Content-quality evaluation

### 📱 Platform-Aware Analysis

Supports:

* Instagram
* LinkedIn
* X / Twitter
* Facebook
* General social media content

The selected platform influences the engagement scoring and recommendations generated for the uploaded content.

### 📈 Engagement Insights

* Engagement score out of 100
* Platform-specific scoring
* Actionable recommendations
* Loading feedback during analysis
* Error handling for unreadable or unsupported content

---

## 🔄 Application Workflow

```text
                 PDF / Image Upload
                         │
                         ▼
                File Type Detection
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
       Digital PDF              Image / Scan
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
              Content Analysis Engine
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

The application first determines whether the uploaded content is a PDF or image.

* **Digital PDFs** are processed using **PyMuPDF**.
* **Scanned PDFs and images** are processed using **Tesseract OCR**.
* Extracted text is cleaned and passed to the content-analysis pipeline.
* The analyzer evaluates multiple content characteristics such as hooks, sentiment, hashtags, calls to action, and readability.
* The selected social media platform is used to generate platform-specific scoring and recommendations.

This creates a complete pipeline from **raw document → extracted text → content analysis → engagement score → recommendations**.

---

## 📊 Analysis Performed

The application evaluates content using multiple signals:

| Analysis               | Purpose                                                          |
| ---------------------- | ---------------------------------------------------------------- |
| **Hook Strength**      | Evaluates how effectively the content captures initial attention |
| **Sentiment**          | Identifies the overall sentiment of the content                  |
| **Hashtag Analysis**   | Evaluates hashtag usage and patterns                             |
| **CTA Detection**      | Detects calls to action within the content                       |
| **Readability**        | Evaluates how easy the content is to read                        |
| **Engagement Scoring** | Combines analyzed signals into an engagement score               |
| **Platform Analysis**  | Adapts scoring and recommendations to the selected platform      |

The resulting signals are combined to produce a **platform-specific engagement score out of 100** along with recommendations for improving the content.

---

## 🛠️ Technology Stack

### Core

* **Python**
* **Streamlit**

### Document Processing

* **PyMuPDF**
* **Pytesseract**
* **Tesseract OCR**
* **Pillow**

### Text Analysis

* **Regular Expressions**
* Custom rule-based content analysis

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

Tesseract OCR is required for image-based and scanned content.

For Streamlit deployment, the required system dependency is provided through:

```text
packages.txt
```

For local development, install Tesseract OCR for your operating system and ensure it is available to the application.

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

* Document processing
* OCR
* Text preprocessing
* Rule-based content analysis
* Scoring systems
* Platform-specific recommendation logic
* Interactive web application development

---

## 🔮 Future Improvements

* 🤖 Semantic analysis using NLP or embeddings
* 🧠 LLM-assisted content recommendations
* 📊 Historical content comparison
* 📈 Content-performance tracking
* 🎯 More personalized recommendations
* 📱 Support for additional social platforms
* 🖼️ Improved OCR for complex layouts
* 📑 Support for additional document formats
* 📊 Analytics dashboard for multiple content items

---

## ⚠️ Limitations

The current version primarily uses **rule-based content analysis and predefined scoring logic**.

Therefore, the system may not fully understand:

* Context-dependent language
* Sarcasm or nuanced sentiment
* Industry-specific terminology
* Complex visual layouts
* Semantic relationships between concepts

The generated engagement score should therefore be treated as an **analytical indicator rather than a prediction of actual social-media performance**.

---

## 📌 Technical Notes

* PyMuPDF is used for extracting text from digital PDFs.
* Tesseract OCR is used for image-based and scanned content.
* The application uses platform-specific scoring logic.
* Content analysis is performed on extracted text.
* The application is deployed using Streamlit.

---

## 👨‍💻 Author

**Suraj Goyal**

Computer Science Student · Python · AI/ML · Web Development · DSA

---

⭐ **Explore the project, try the live demo, and feel free to star the repository if you find it useful.**
