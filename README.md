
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
Reusable Multi-page OCR Engine
        │
        ▼
Structured Raw OCR Data
        │
        ▼
Raw OCR JSON Storage
        │
        ▼
Text Cleaning and Normalization
        │
        ▼
Question-wise Answer Segmentation
        │
        ▼
Structured Question-Answer JSON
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

**OCR Engine**

- Reusable object-oriented OCR engine using PaddleOCR
- Encapsulation of OCR functionality within the `OCREngine` class
- Single model initialization per engine instance
- Reuse of the initialized OCR model across multiple pages
- Integration with the existing image validation module
- Extraction of handwritten text
- Extraction of recognition confidence scores
- Extraction of polygon coordinates and rectangular bounding boxes
- Validation of image-level OCR result count
- Validation of corresponding OCR field lengths
- Standardized region-level data representation
- Page-level metadata management
- Combined raw text generation
- Sequential multi-page OCR processing
- Conversion of numerical and coordinate data into JSON-compatible Python data types
- Preservation of raw recognized text without automatic spelling correction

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

## OCR Engine Architecture

The OCR engine is implemented using Object-Oriented Programming to provide a reusable and maintainable interface for handwritten text extraction.

### Class Structure

```text
OCREngine
    │
    ├── __init__()
    │       └── Initialize PaddleOCR model
    │
    ├── extract_page(image_path, page_number=1)
    │       ├── Validate and load image
    │       ├── Execute OCR prediction
    │       ├── Extract required OCR fields
    │       ├── Create region-level dictionaries
    │       └── Return page-level structured data
    │
    └── extract_document(image_paths)
            ├── Process images sequentially
            ├── Reuse initialized OCR model
            └── Return document-level page results
```

### Model Initialization and Reuse

The PaddleOCR model is initialized once when an `OCREngine` object is created.

The same initialized model is reused for subsequent image processing operations.

This approach avoids repeated model initialization overhead and supports efficient sequential processing of multi-page answer sheets.

Sequential processing has been selected for the current MVP to limit memory consumption and maintain implementation simplicity.

### OCR Field Selection

The OCR engine extracts four essential fields from the PaddleOCR result.

| PaddleOCR Field | Purpose |
|---|---|
| `rec_texts` | Recognized handwritten text |
| `rec_scores` | Recognition confidence scores |
| `rec_polys` | Polygon coordinates of recognized text regions |
| `rec_boxes` | Rectangular bounding boxes of recognized text regions |

These fields preserve both textual and spatial information required by subsequent pipeline components.

Spatial information is intended to support:

- Question-wise answer segmentation
- Reading order analysis
- Text region cropping
- Answer sheet visualization
- Highlighting uncertain OCR regions during faculty review

### Region-level Data Structure

Each recognized text region is represented using a standardized Python dictionary.

The following example is based on an actual OCR result obtained during manual testing.

```json
{
    "region_id": 1,
    "text": "Thrashing",
    "confidence": 0.9979985356330872,
    "polygon": [
        [65, 0],
        [209, 0],
        [209, 46],
        [65, 46]
    ],
    "bbox": [65, 0, 209, 46]
}
```

The standardized representation reduces dependency on PaddleOCR-specific output structures and allows subsequent modules to consume a consistent data format.

### Page-level Data Structure

Each processed page contains:

| Field | Description |
|---|---|
| `page_number` | Sequential page number |
| `image_path` | Source image path |
| `total_regions` | Number of recognized text regions |
| `raw_text` | Combined recognized text |
| `regions` | Detailed region-level OCR data |

Raw text is generated by combining recognized text regions in their returned OCR order.

Recognition errors are intentionally preserved at this stage to maintain the original OCR output for subsequent processing, debugging, and evaluation.

### Multi-page Processing

The OCR engine accepts a list of image paths and processes each image sequentially.

Each processed page is assigned a page number, and the resulting page dictionaries are collected into a document-level list.

The existing PDF renderer returns image paths in a format compatible with this OCR interface.

Persistent JSON storage and complete PDF-to-OCR pipeline integration are planned for the next development stage.

## OCR Engine — Manual Verification

The reusable OCR engine was manually tested using two existing handwritten image samples.

| Input | Page Number | Recognized Regions |
|---|---:|---:|
| Handwritten theory answer | 1 | 25 |
| Scanned page containing text and diagrams | 2 | 40 |
| **Total** | **2 Pages** | **65** |

### Verified Functionality

- Successful PaddleOCR model initialization
- Successful use of locally cached model files
- Original image loading and validation
- Single-image OCR extraction
- Successful extraction of all four required OCR fields
- Equal lengths of recognized text, confidence, polygon, and bounding box collections
- Region-wise data mapping
- Conversion to standard Python data types
- Page-level metadata generation
- Combined raw text generation
- Sequential processing of multiple pages
- Reuse of a single initialized OCR model

The recognized region counts represent OCR extraction results and do not establish recognition or detection accuracy.

Formal accuracy evaluation requires manually verified ground-truth annotations and appropriate quantitative metrics.

## Identified Limitations

### OCR and Image Processing Limitations

- Handwritten character recognition errors
- Missing or incorrectly recognized words
- Recognition errors involving technical terminology
- Incomplete recognition of handwritten diagram labels
- Inability of text OCR alone to interpret diagram structures and relationships
- Dependence on image quality and handwriting readability
- Potential differences between OCR coordinate space and original image coordinates due to internal document correction
- Reading order has not yet been independently validated for complex page layouts

OCR confidence scores represent model recognition confidence and must not be interpreted as answer correctness or measured recognition accuracy.

Diagram-based evaluation will require additional visual analysis or faculty review.

## 🚧 Next Development Stage

The current priority is completing the functional MVP pipeline.

- Raw OCR JSON storage
- Integration of PDF rendering, image validation, and OCR
- Text cleaning and normalization
- Question-wise answer segmentation
- Structured question-answer JSON generation
- Reference answer and rubric management
- Semantic answer evaluation
- Suggested mark allocation and feedback generation
- Faculty review and approval
- End-to-end pipeline verification

## 📅 Planned Enhancements and Evaluation

### Quantitative OCR Evaluation

- Manually verified ground-truth text preparation
- Word Error Rate (WER) calculation
- Character Error Rate (CER) calculation
- Ground-truth text region annotation
- Intersection over Union (IoU) calculation
- Text detection Precision, Recall, and F1 Score
- Comparative evaluation across preprocessing strategies
- Performance evaluation across different handwriting styles and image conditions

Detailed quantitative OCR benchmarking has been deferred to prioritize completion of the functional MVP.

### Additional Planned Features

- OCR caching using image hashing
- Extended metadata management
- Confidence-based manual review
- Advanced reading order analysis
- Improved text and diagram segmentation
- Mathematical expression recognition
- Diagram-based answer evaluation
- Support for different examination patterns
- Configurable marking schemes
- Full stack web application
- Database integration
- Verified feedback-based system improvement

## Automated Testing

The project uses pytest for automated unit testing and regression testing.

| Component | Test Cases | Status |
|---|---:|---|
| PDF Loader | 4 | Passed |
| PDF Renderer | 2 | Passed |
| Image Validation and Loading | 5 | Passed |
| **Total Automated Tests** | **11** | **All Passed in Last Verified Run** |

Last verified automated test execution: 11 passed in 0.94 seconds.

The reusable OCR engine has been manually verified using single-page and multi-page inputs. Automated tests for the OCR engine are planned.

Tests use temporary files, synthetic images, and isolated directories to avoid dependencies on personal documents or generated project files.

Run tests using:

```bash
python -m pytest tests/ -v
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core application development |
| OpenCV | Image loading and computer vision |
| NumPy | Numerical and image data processing |
| PaddleOCR | Text detection and recognition |
| PaddlePaddle | Deep learning model execution |
| pypdfium2 | PDF processing and rendering |
| Pillow | Image handling |
| pytest | Automated testing |
| Git | Version control |
| GitHub | Source code management |

## Installation and Environment Setup

Python 3.11 is used for the current development environment.

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Project Dependencies

```bash
python -m pip install -r requirements.txt
```

### Install Development Dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### Verify Dependency Consistency

```bash
python -m pip check
```

### Current Pinned Dependencies

| Dependency | Version |
|---|---|
| pypdfium2 | 5.12.1 |
| Pillow | 12.1.0 |
| opencv-contrib-python | 4.10.0.84 |
| paddleocr | 3.7.0 |
| paddlepaddle | 3.2.0 |

The installed development environment has been verified using `pip check`, with no broken requirements reported.

A complete fresh-environment installation test has not yet been performed.

PaddleOCR may download required model files during the first execution. Subsequent executions can reuse locally cached models.

## Development Approach

The project follows an iterative development approach focused on building a functional Minimum Viable Product (MVP) before introducing advanced features and optimizations.

Engineering decisions are guided by practical experiments, observed results, and current system requirements.

Development practices include:

- Modular programming
- Object-Oriented Programming
- Encapsulation
- Abstraction
- Loose coupling
- DRY principle
- Single Responsibility Principle
- YAGNI principle
- Fail-fast validation
- Exception handling
- Resource management
- Model instance reuse
- Structured data representation
- Evidence-based technology selection
- Manual functionality verification
- Automated testing and regression testing
- Meaningful and incremental Git commits

## Responsible AI and Faculty Supervision

The system is intended to assist educators rather than replace human evaluation.

The proposed evaluation workflow maintains faculty supervision through:

- Faculty-approved reference answers
- Configurable marking rubrics
- Suggested rather than automatically finalized marks
- Manual review of uncertain or incomplete results
- Faculty correction and approval of generated evaluations
- Preservation of original answer sheet content for verification

Student answer sheets and generated evaluation data should be handled securely and should not be published to public repositories without appropriate authorization.

## Project Status

**Under active development — Iteration 1: Core MVP Pipeline**

### Progress Checklist

- [x] Initial image processing experiments
- [x] PDF loading and validation
- [x] Multi-page PDF-to-image conversion
- [x] Image validation and loading
- [x] Comparative preprocessing experiments
- [x] Default OCR input strategy selection
- [x] Reusable object-oriented OCR engine
- [x] Single model initialization and reuse
- [x] Structured region-level OCR extraction
- [x] Page-level OCR representation
- [x] Multi-page OCR processing
- [x] Manual OCR engine verification
- [ ] Automated OCR engine tests
- [ ] Raw OCR JSON storage
- [ ] End-to-end PDF-to-OCR integration
- [ ] Text cleaning and normalization
- [ ] Question-wise answer segmentation
- [ ] Reference answer and rubric management
- [ ] Semantic answer evaluation
- [ ] Suggested marks and feedback generation
- [ ] Faculty review and approval
- [ ] End-to-end MVP verification
- [ ] Quantitative OCR performance evaluation
- [ ] Full stack application development

**Last updated: 8 December 2026**
