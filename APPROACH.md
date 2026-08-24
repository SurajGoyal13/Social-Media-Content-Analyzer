# Approach

The application is designed as a lightweight document-processing and content-analysis pipeline. Users can upload either PDF files or image files through a simple Streamlit interface. PDF files are processed using PyMuPDF to extract structured page text, while image files are processed using Tesseract OCR to convert visible text into machine-readable content.

The extracted content is normalized and analyzed using independent heuristics. The system evaluates the opening hook, sentiment, readability, hashtag usage, call-to-action presence, and overall engagement potential. These components are combined into an engagement score to provide an interpretable measure of content quality.

The application also supports platform selection for Instagram, LinkedIn, X/Twitter, and Facebook. Platform-specific rules generate additional recommendations based on the selected platform.

The implementation separates document extraction, OCR, analysis logic, and the user interface, making the application easier to maintain and extend.