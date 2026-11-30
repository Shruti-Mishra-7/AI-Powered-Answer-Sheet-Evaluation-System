# AI-Powered Answer Sheet Evaluation System

## Project Overview

The AI-Powered Answer Sheet Evaluation System aims to assist in the evaluation of handwritten answer sheets using Computer Vision, OCR, NLP, and Machine Learning.

Traditional answer evaluation is time-consuming, difficult to scale, and prone to inconsistencies. This project aims to build an intelligent pipeline capable of extracting handwritten answers, understanding their content, comparing them with faculty-approved reference answers, and generating suggested marks and feedback.

The final evaluation remains under faculty supervision, allowing educators to review, modify, and approve the generated marks.

## System Pipeline

```text
Scanned Answer Sheet (PDF)
        │
        ▼
PDF Loading and Validation
        │
        ▼
PDF-to-Image Conversion
        │
        ▼
Image Preprocessing (Computer Vision)
        │
        ▼
OCR (PaddleOCR)
        │
        ▼
Raw OCR Text Storage
        │
        ▼
Text Cleaning and Normalization
        │
        ▼
Question-wise Answer Segmentation
        │
        ▼
Structured JSON
        │
        ▼
Reference-based Semantic Evaluation
        │
        ▼
Suggested Marks and Feedback
        │
        ▼
Faculty Review and Approval
        │
        ▼
Final Results
```

## Current Development Status

### ✅ Completed MVP Components

**PDF Loader**

- PDF path acceptance and file existence validation
- File extension validation
- PDF opening and page count extraction
- Exception handling for invalid inputs
- Reusable function implementation

**PDF Renderer**

- Multi-page PDF-to-image conversion
- Organized output directory creation
- Sequential PNG filename generation
- Resource management during page processing
- Return of generated image paths

### ✅ Initial Experiments Completed

- Image loading using OpenCV
- Grayscale conversion
- Adaptive Gaussian thresholding
- Noise removal using contour filtering
- Contour detection
- Bounding box generation
- Dilation-based text grouping
- PaddleOCR integration and initial handwritten text extraction
- OCR testing on multiple handwritten samples

### 🚧 Next Development Stage

- Modular image preprocessing
- Integration of PDF renderer with the preprocessing pipeline
- Modular OCR implementation

### 📅 Planned Features

- OCR caching using image hashing
- Metadata management
- Raw OCR text storage
- Text cleaning and normalization
- Question-answer segmentation
- Structured JSON generation
- Reference answer and rubric management
- Semantic answer evaluation
- Suggested mark allocation and feedback generation
- Faculty review and approval
- Full stack web application
- Verified feedback-based system improvement

## Automated Testing

The project uses pytest for automated unit testing and regression testing.

| Component | Test Cases | Status |
|---|---:|---|
| PDF Loader | 4 | Passed |
| PDF Renderer | 2 | Passed |
| **Total** | **6** | **All Passed** |

Tests use temporary files and isolated directories to avoid dependencies on personal documents or generated project files.

Run tests using:

```bash
python -m pytest tests/ -v
```

## Technology Stack

- Python 3.11
- OpenCV
- PaddleOCR
- PaddlePaddle
- pypdfium2
- Pillow
- pytest
- Git and GitHub

## Development Approach

The project follows an iterative development approach focused on building a functional Minimum Viable Product (MVP) before introducing advanced features and optimizations.

Development practices include:

- Modular programming
- DRY principle
- Exception handling
- Resource management
- Automated testing and regression testing
- Meaningful and incremental Git commits

## Project Status

**Under active development — Iteration 1: Core MVP Pipeline**

Last updated: 30 November 2026