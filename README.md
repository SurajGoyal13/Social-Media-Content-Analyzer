# Social Media Content Analyzer

A document-based social media content analysis application that extracts text from PDF files and images, evaluates content quality, and provides actionable engagement improvement suggestions.

## Features

- PDF document upload
- Image upload
- Drag-and-drop / file picker support
- PDF text extraction
- OCR for scanned/image-based content
- Platform selection
- Hook strength analysis
- Sentiment analysis
- Hashtag analysis
- Call-to-action detection
- Readability analysis
- Engagement score
- Platform-specific improvement suggestions
- Loading state during analysis
- Error handling for invalid or unreadable content

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow
- Pandas
- NLTK
- TextBlob

## Workflow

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
Engagement Score
        ↓
Platform-Specific Suggestions