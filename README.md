# Social Media Content Analyzer

A document-based social media content analysis application that extracts text from PDF files and images, evaluates content quality, and provides actionable, platform-specific engagement recommendations.

## 🚀 Live Demo

[Try the Social Media Content Analyzer](https://social-media-content-analyzer-13.streamlit.app/)

## ✨ Features

- PDF document upload
- Image upload
- Drag-and-drop / file picker support
- PDF text extraction
- OCR for scanned and image-based content
- Platform selection
- Hook strength analysis
- Sentiment analysis
- Hashtag analysis
- Call-to-action detection
- Readability analysis
- Platform-specific engagement scoring
- Platform-specific recommendations
- Engagement score out of 100
- Loading feedback during analysis
- Error handling for unreadable content
- Extracted-text preview

## 🛠️ Technology Stack

- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow
- Regular Expressions

## 📱 Supported Platforms

- Instagram
- LinkedIn
- X / Twitter
- Facebook
- General

## 🔄 How It Works

```text
PDF / Image Upload
        ↓
File Type Detection
        ↓
PDF Text Extraction / OCR
        ↓
Text Preprocessing
        ↓
Content Analysis
        ↓
Hook + Sentiment + Hashtags + CTA + Readability
        ↓
Platform-Specific Engagement Scoring
        ↓
Actionable Recommendations
```

The application identifies the uploaded file type and extracts its text. Digital PDFs are processed using PyMuPDF, while image-based content is processed using Tesseract OCR.

The extracted text is then analyzed for content quality and engagement-related characteristics. The selected social media platform is used to apply platform-specific engagement scoring and recommendations.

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

Tesseract OCR is required for processing image-based content.

The project includes `packages.txt` for the required system dependency when deployed through Streamlit.

For local development, install Tesseract OCR on your operating system and make sure it is available to the application.

## ▶️ Usage

Run the application from the project directory:

```bash
streamlit run app.py
```

Then:

1. Select the target social media platform.
2. Upload a PDF or supported image file.
3. Click **Analyze Content**.
4. Review the engagement score and analysis.
5. Review the platform-specific recommendations.

## 📁 Project Structure

```text
Social-Media-Content-Analyzer/
│
├── app.py
├── analyzer.py
├── document_parser.py
├── ocr_engine.py
├── requirements.txt
├── packages.txt
├── README.md
├── APPROACH.md
└── .gitignore
```

## 📊 Analysis Performed

The application evaluates uploaded content using multiple content-quality signals, including:

- Hook strength
- Sentiment
- Hashtag usage
- Call-to-action presence
- Readability
- Engagement-related characteristics

These signals are combined with the selected platform to generate a platform-specific engagement score and actionable recommendations.

## 🎯 Project Goal

This project demonstrates the practical implementation of a document-based social media content analysis system using Python and Streamlit.

It focuses on extracting content from real-world documents and images, evaluating important content characteristics, and providing actionable recommendations tailored to different social media platforms.

## 🔮 Future Improvements

- Add more platform-specific scoring factors
- Improve recommendation personalization
- Add support for additional document and image formats
- Add historical analysis and comparison
- Add content performance tracking
- Improve OCR accuracy for complex documents
- Add additional social media platforms

## 📌 Notes

- PDF text extraction is handled using PyMuPDF.
- Image-based content is processed using Tesseract OCR.
- The application is designed for document-based content analysis.
- Platform-specific scoring and recommendations are generated based on the selected platform and analyzed content.

## 👨‍💻 Author

**Suraj Goyal** (Email:surajgoyal0113@gmail.com)
Computer Science Student | Python | AI/ML | Web Development | DSA
