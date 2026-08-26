# Social Media Content Analyzer

A document-based social media content analysis application that extracts text from PDF files and images, evaluates content quality, and provides actionable, platform-specific engagement recommendations.

## 🚀 Live Demo

[Try the Social Media Content Analyzer](https://social-media-content-analyzer-13.streamlit.app/)

## ✨ Features

- PDF document upload
- Image upload
- PDF text extraction
- OCR for scanned/image-based content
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

## 📊 Supported Platforms

- Instagram
- LinkedIn
- X / Twitter
- Facebook
- General

## 🔄 Workflow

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
