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
Image Validation and Loading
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

**Image Validation and Loading**

- Image path acceptance and file existence validation
- PNG, JPG, and JPEG format support
- Image readability and corruption detection
- Image decoding using OpenCV
- Exception handling for invalid images
- Reusable image loading function
- Preservation of original image content

### ✅ Initial Experiments Completed

- Image loading using OpenCV
- Grayscale conversion
- Adaptive Gaussian thresholding
- Noise removal using contour filtering
- Contour detection
- Bounding box generation
- Dilation-based text grouping
- Initial handwritten text extraction using PaddleOCR
- OCR testing on multiple handwritten samples
- Comparative evaluation of image preprocessing strategies

## Image Preprocessing Experiments

Multiple image representations were evaluated to determine their suitability for handwritten text recognition.

The experiments included a handwritten theory page with uneven lighting and a properly scanned page containing handwritten text and diagrams.

### Preliminary Observations

| Image Representation | Handwritten Theory | Scanned Diagram Page |
|---|---|---|
| Original | Good recognition | Best overall among tested inputs |
| Grayscale | Slight improvement over original | Not tested |
| Normal Binary | Increased recognition errors | Reduced recognition quality |
| Inverted Binary | Increased recognition errors | Reduced recognition quality |

These observations are preliminary and based on a limited number of samples.

### Architecture Decision

Based on the initial experiments, original images have been selected as the default OCR input for the MVP.

Adaptive thresholding and other image transformations are not mandatory stages of the current pipeline.

This decision aims to:

- Preserve original visual information
- Avoid losing faint handwriting details
- Reduce unnecessary preprocessing operations
- Avoid redundant image storage
- Maintain a simple and efficient MVP architecture

Grayscale conversion, adaptive thresholding, and contour-based operations remain available as experimental techniques for future evaluation and segmentation requirements.

### Identified Limitations

- Handwritten character recognition errors
- Missing or incorrectly recognized words
- Incomplete recognition of handwritten diagram labels
- Inability of text OCR alone to interpret diagram structures and relationships

Diagram-based evaluation will require additional visual analysis or faculty review.

### 🚧 Next Development Stage

- Quantitative OCR performance evaluation
- Word Error Rate (WER) calculation
- Character Error Rate (CER) calculation
- Text detection evaluation using Precision, Recall, F1 Score, and IoU
- Modular OCR implementation
- Integration of PDF rendering, image validation, and OCR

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
| Image Validation and Loading | 5 | Passed |
| **Total** | **11** | **All Passed** |

Latest test execution: 11 passed in 0.94 seconds.

Tests use temporary files, synthetic images, and isolated directories to avoid dependencies on personal documents or generated project files.

Run tests using:

```bash
python -m pytest tests/ -v
```

## Technology Stack

- Python 3.11
- OpenCV
- NumPy
- PaddleOCR
- PaddlePaddle
- pypdfium2
- Pillow
- pytest
- Git and GitHub

## Development Approach

The project follows an iterative development approach focused on building a functional Minimum Viable Product (MVP) before introducing advanced features and optimizations.

Engineering decisions are guided by practical experiments, observed results, and current system requirements.

Development practices include:

- Modular programming
- DRY principle
- Single Responsibility Principle
- YAGNI principle
- Fail-fast validation
- Exception handling
- Resource management
- Evidence-based technology selection
- Automated testing and regression testing
- Meaningful and incremental Git commits

## Project Status

**Under active development — Iteration 1: Core MVP Pipeline**

Last updated: 1 December 2026