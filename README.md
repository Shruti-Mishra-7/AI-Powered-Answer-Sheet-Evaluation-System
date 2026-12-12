
# AI-Powered Answer Sheet Evaluation System

## Project Overview

The AI-Powered Answer Sheet Evaluation System aims to assist in the evaluation of handwritten answer sheets using Computer Vision, OCR, Natural Language Processing, and Machine Learning.

Traditional answer evaluation is time-consuming, difficult to scale, and prone to inconsistencies. This project addresses these challenges by developing an intelligent pipeline capable of extracting handwritten answers, identifying their corresponding questions, understanding their content, comparing them with faculty-approved reference answers, and generating suggested marks and feedback.

The project is motivated by practical experience in examination paper evaluation and the challenges associated with repetitive manual assessment.

The system follows a human-in-the-loop evaluation approach. AI-generated marks remain suggestions until reviewed and approved by faculty members.

## Project Objectives

- Reduce repetitive manual answer evaluation workload.
- Extract handwritten text from scanned examination documents.
- Organize extracted answers according to examination questions.
- Preserve original OCR output and supporting spatial information.
- Evaluate conceptual correctness rather than exact word matching.
- Support concept-based partial marking.
- Generate explainable marks and evaluation feedback.
- Identify uncertain recognition and evaluation results.
- Improve evaluation consistency while maintaining faculty control.
- Establish measurable OCR and grading performance.

## System Pipeline

```text
Scanned Answer Sheet (PDF / Image)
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
Reusable OCR Engine (PaddleOCR)
                │
                ▼
Structured OCR Region Extraction
                │
                ▼
Page-level and Document-level OCR Data
                │
                ▼
Raw OCR JSON Storage
                │
                ▼
Question-wise Answer Segmentation
                │
                ▼
Structured Question-wise Answers
                │
                ▼
Reference Answers and Marking Rubrics
                │
                ▼
Semantic Answer Evaluation
                │
                ▼
Suggested Marks and Feedback
                │
                ▼
Faculty Review and Modification
                │
                ▼
Faculty Approval
                │
                ▼
Final Results
```

Direct image inputs bypass PDF loading and rendering.

Text normalization may be introduced where necessary without modifying the original OCR data.

## Current Development Status

### Completed MVP Components

#### PDF Loader

- PDF path acceptance and file existence validation.
- File extension validation.
- PDF opening and page count extraction.
- Exception handling for invalid inputs.
- Reusable function implementation.

#### PDF Renderer

- Multi-page PDF-to-image conversion.
- Organized output directory creation.
- Sequential PNG filename generation.
- Resource management during page processing.
- Return of generated image paths.

#### Image Validation and Loading

- Image path acceptance and file existence validation.
- PNG, JPG, and JPEG format support.
- Image readability and corruption detection.
- Image decoding using OpenCV.
- Exception handling for invalid images.
- Reusable image loading function.
- Preservation of original image content.

#### Reusable OCR Engine

- Object-oriented OCR engine implementation.
- Integration of PaddleOCR for handwritten text extraction.
- Single model initialization per engine instance.
- Model reuse across multiple pages.
- Structured region-level text extraction.
- Recognition confidence preservation.
- Polygon and bounding box preservation.
- Page-level OCR representation.
- Multi-page document processing.
- Conversion of NumPy coordinate arrays into JSON-compatible Python lists.

#### Raw OCR JSON Storage

- Persistent storage of extracted OCR results.
- Structured document-level JSON representation.
- Preservation of page-level and region-level OCR data.
- UTF-8 JSON serialization.
- Automatic output directory creation.
- Reusable JSON saving and loading functions.
- Separation of OCR inference and data persistence.
- Access to previously extracted OCR results without repeated model inference.

#### OCR Pipeline Integration

- Support for scanned PDF and direct image inputs.
- Integration of PDF rendering, image validation, OCR, and JSON storage.
- Automatic output path generation.
- Document-level page and region counts.
- Successful manual image-to-JSON verification.
- Successful manual multi-page PDF-to-JSON verification.

#### Examination Configuration

- Central JSON-based examination configuration.
- Examination identification and subject information.
- Question identifiers and question text.
- Question-wise maximum marks.
- Total examination marks.
- Foundation for future reference answer and rubric integration.

#### Question-wise Answer Segmentation

- Examination-aware question identification.
- Regular expression-based question marker detection.
- Support for multiple explicit question numbering formats.
- Question identifier standardization.
- Validation against configured examination questions.
- Preservation of numbered points within answers.
- Consecutive cross-page answer continuation.
- Preservation of nonsequential question attempts.
- Preservation of repeated answer fragments.
- Invalid question identifier detection.
- Unassigned content preservation.
- Region-level source metadata preservation.
- Automated verification using synthetic OCR data.

#### Examination Configuration Validation

- Validation of required examination fields.
- Examination identifier and subject validation.
- Validation of non-empty question collections.
- Question identifier validation.
- Duplicate question identifier detection.
- Positive and finite maximum marks validation.
- Rejection of invalid numeric values and Boolean marks.
- Total examination marks consistency checks.
- Exception handling for invalid configurations.
- Automated validation tests.

The current marks consistency validation supports examinations in which all configured questions are compulsory. Optional questions, OR alternatives, and examination-specific attempt rules will be supported in future iterations.

## Image Preprocessing Experiments

Multiple image representations were evaluated to determine their suitability for handwritten text recognition.

The experiments included a handwritten theory page with uneven lighting and a properly scanned page containing handwritten text and diagrams.

### Techniques Explored

- Image loading using OpenCV.
- Grayscale conversion.
- Adaptive Gaussian thresholding.
- Normal binary thresholding.
- Inverted binary thresholding.
- Noise removal using contour filtering.
- Contour detection.
- Bounding box generation.
- Dilation-based text grouping.
- Handwritten text extraction using PaddleOCR.
- Comparative evaluation of image preprocessing strategies.

### Preliminary Observations

| Image Representation | Handwritten Theory | Scanned Diagram Page |
|---|---|---|
| Original | Good recognition | Best overall among tested inputs |
| Grayscale | Slight improvement in some portions | Not tested |
| Normal Binary | Increased recognition errors | Reduced recognition quality |
| Inverted Binary | Increased recognition errors | Reduced recognition quality |

These observations are qualitative and based on a limited number of samples.

Formal recognition accuracy measurements have not yet been performed.

### Architecture Decision

Based on the initial experiments, original images have been selected as the default OCR input for the MVP.

Adaptive thresholding and other image transformations are not mandatory stages of the current pipeline.

This decision aims to:

- Preserve original visual information.
- Avoid losing faint handwriting details.
- Reduce unnecessary preprocessing operations.
- Avoid redundant image storage.
- Maintain a simple and efficient MVP architecture.

Grayscale conversion, adaptive thresholding, and contour-based operations remain available as experimental techniques for future evaluation and segmentation requirements.

## OCR Engine Architecture

The OCR engine follows an object-oriented design using a reusable `OCREngine` class.

The OCR model is initialized once per engine instance and reused while processing multiple pages.

This avoids repeated model initialization during document processing.

The object-oriented approach provides encapsulation and a consistent interface for downstream modules.

### Extracted OCR Information

| Field | Purpose |
|---|---|
| Recognized text | Represents extracted handwritten content |
| Recognition confidence | Supports uncertainty analysis and manual review |
| Polygon | Preserves detailed text-region boundaries |
| Bounding box | Represents rectangular text-region coordinates |
| Region ID | Identifies individual recognized regions within a page |
| Page number | Identifies the source page |
| Image path | References the image used for OCR |

Recognition confidence represents the model's confidence in its prediction. It does not directly represent measured OCR accuracy or answer correctness.

The alignment of OCR coordinates with original input images requires further verification because internal document orientation correction and unwarping may affect the coordinate space.

### OCR Extensibility

The project maintains a standardized OCR output structure so downstream modules do not need to depend directly on PaddleOCR's internal result representation.

Alternative OCR engines may be introduced through compatible adapters if quantitative evaluation demonstrates a practical requirement.

No alternative OCR engine has been integrated at the current stage.

## Structured OCR Data

### Region-level Representation

Each recognized region contains:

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

Region identifiers are local to individual pages. Document-wide region identification requires both the page number and region ID.

### Page-level Representation

Each processed page contains:

- Page number.
- Source image path.
- Total recognized regions.
- Raw OCR text.
- Structured OCR regions.

Raw text is generated by joining recognized text regions in their returned OCR order.

Original page formatting, paragraph spacing, and logical reading order are not guaranteed to be reconstructed completely.

### Document-level Representation

The complete OCR document contains:

- Total processed pages.
- Total recognized regions.
- Collection of page-level OCR results.

This representation enables subsequent modules to process stored OCR data independently of the recognition engine.

## Manual OCR Verification

The reusable OCR engine and integrated pipeline have been manually tested using handwritten theory and diagram-containing documents.

### Reusable OCR Engine Verification

| Input | Recognized Regions |
|---|---:|
| Handwritten theory image | 25 |
| Scanned diagram-containing image | 40 |
| **Total** | **65** |

Both images were processed using the same initialized OCR engine instance.

### Integrated OCR Pipeline Verification

| Input Type | Pages | Recognized Regions | JSON Storage |
|---|---:|---:|---|
| Handwritten theory image | 1 | 25 | Successful |
| Multi-page scanned PDF | 3 | 90 | Successful |

The integrated pipeline successfully processed both input formats and stored structured OCR results in JSON files.

These results establish functional integration, not recognition accuracy.

## Examination Configuration and Segmentation

The segmentation module uses examination-aware question identification rather than unrestricted question number detection.

A central JSON configuration provides the valid question identifiers for the examination.

### Example Examination Configuration

```json
{
    "exam_id": "OS_TEST_01",
    "subject": "Operating Systems",
    "total_marks": 20,
    "questions": [
        {
            "question_id": "1a",
            "question_text": "Explain Thrashing.",
            "max_marks": 5
        },
        {
            "question_id": "1b",
            "question_text": "Explain Paging.",
            "max_marks": 5
        },
        {
            "question_id": "2",
            "question_text": "Explain CPU Scheduling.",
            "max_marks": 10
        }
    ]
}
```

The above configuration represents a synthetic examination used during development.

The same configuration will eventually contain faculty-approved reference answers and marking rubrics.

### Current Segmentation Behaviour

| Scenario | Current Behaviour |
|---|---|
| Explicit question marker | Identifies the corresponding question |
| Valid configured question ID | Creates a new answer fragment |
| Invalid question ID | Flags the region for review |
| Numbered points within an answer | Retains them within the active answer |
| Consecutive page continuation | Maintains the active question context |
| Repeated question identifier | Preserves separate answer fragments |
| Content before the first question | Retains as unassigned content |
| Bare question number | Not automatically recognized |
| Split question marker | Not currently supported |
| OCR-corrupted question marker | Not reliably supported |

The current MVP uses explicit question markers such as `Q1.`, `Q2.`, `Q1(a)`, and similar supported formats.

More flexible question identification will be introduced only when justified by practical requirements.

### Current Limitations

- Segmentation has been verified using synthetic OCR data.
- Real handwritten multi-question answer-sheet verification is pending.
- Spatial information is preserved but not yet used in segmentation decisions.
- Repeated answer fragments are not automatically classified as continuations or reattempts.
- Institutional headers and footers are not automatically removed.
- Roll number extraction is not yet implemented.
- Unrecognized question markers may cause incorrect answer grouping.
- The current implementation retains question markers in the combined answer text.

## Human-in-the-Loop Evaluation

The system is designed to assist faculty rather than replace human examiners.

The intended evaluation workflow includes:

1. Faculty provides the question paper, reference answers, and marking criteria.
2. The student answer sheet is processed using OCR.
3. Extracted answers are organized according to examination questions.
4. The evaluation engine generates suggested marks and supporting feedback.
5. Uncertain recognition, segmentation, or evaluation results are flagged.
6. Faculty reviews the original answer and generated evaluation.
7. Faculty can modify suggested marks and feedback.
8. Final results are generated only after faculty approval.

### Evaluation Principles

- Conceptual correctness takes priority over exact wording.
- Semantically equivalent explanations should be accepted.
- Partial marks should be based on faculty-approved concept checkpoints.
- Answer length and keyword frequency alone must not determine marks.
- Duplicate explanations should not receive duplicate credit.
- Contradictions and incorrect concepts must be considered.
- Minor spelling errors should not independently determine marks.
- Uncertain OCR output must not automatically result in marks deduction.
- Student identity must not influence evaluation.
- Final evaluation authority remains with faculty.

The semantic evaluation engine and marking logic are currently planned components.

## Semantic Evaluation Strategy

Sentence embeddings and cosine similarity will be explored as an initial measurable semantic evaluation baseline.

The baseline will compare student answers against faculty-approved reference answers and rubric checkpoints.

However, semantic similarity alone cannot reliably establish conceptual correctness.

For example, statements containing similar terminology may express opposite meanings because of negation or contradiction.

Therefore, similarity scores will not be treated as the sole authority for assigning final marks.

Future evaluation development will investigate:

- Concept-level semantic matching.
- Rubric-grounded partial marking.
- Contradiction and negation handling.
- Evidence-based evaluation feedback.
- Uncertainty identification.
- Comparison with human-assigned marks.

The final evaluation mechanism will be selected based on experimental evidence, practical requirements, computational constraints, and academic reliability.

## Project Structure

```text
AI-Powered-Answer-Sheet-Evaluation-System/
│
├── config/
│   └── exam_config.json
│
├── data/
│   └── Local development samples
│
├── output/
│   └── Generated images and OCR JSON files
│
├── src/
│   ├── pdf_loader.py
│   ├── pdf_renderer.py
│   ├── image_preprocessor.py
│   ├── preprocessing_experiment.py
│   ├── ocr_engine.py
│   ├── ocr_storage.py
│   ├── ocr_pipeline.py
│   └── answer_segmenter.py
│
├── tests/
│   ├── test_pdf_loader.py
│   ├── test_pdf_renderer.py
│   ├── test_image_preprocessor.py
│   └── test_answer_segmenter.py
│
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

The structure above represents the core development modules and does not include every experimental or local file.

Generated outputs and sensitive examination documents are intended to remain outside version control.

## Technology Stack

### Currently Used

- Python 3.11
- OpenCV
- NumPy
- PaddleOCR
- PaddlePaddle
- pypdfium2
- Pillow
- JSON
- Regular Expressions
- pathlib
- pytest
- Git and GitHub

### Planned Technologies

- jiwer for OCR recognition evaluation.
- Sentence embedding models.
- Cosine similarity-based evaluation.
- Streamlit for the initial faculty review interface.

Additional technologies will be introduced only when supported by practical requirements.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Shruti-Mishra-7/AI-Powered-Answer-Sheet-Evaluation-System.git
```

Navigate to the project directory:

```bash
cd AI-Powered-Answer-Sheet-Evaluation-System
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

Install development dependencies for automated testing:

```bash
python -m pip install -r requirements-dev.txt
```

Verify dependency consistency:

```bash
python -m pip check
```

PaddleOCR may download pretrained model files during the first actual OCR execution.

Previously downloaded model files can be reused when available.

A clean-environment installation test is currently pending.

## Running the OCR Pipeline

Execute:

```bash
python -m src.ocr_pipeline
```

Provide the path to a supported PDF or image when prompted.

The pipeline performs:

1. PDF rendering when required.
2. Image validation and loading.
3. OCR model initialization.
4. Multi-page text recognition.
5. Structured OCR data generation.
6. JSON storage.

The resulting OCR document is stored under:

```text
output/<document_name>/ocr_raw.json
```

The current output naming strategy uses the source filename. Processing different documents with identical filenames may overwrite existing generated outputs.

## Automated Testing

The project uses pytest for automated unit testing and regression testing.

| Component | Test Cases | Status |
|---|---:|---|
| PDF Loader | 4 | Passed |
| PDF Renderer | 2 | Passed |
| Image Validation and Loading | 5 | Passed |
| Answer Segmentation | 3 | Passed |
| Examination Configuration Validation | 9 | Passed |
| **Total** | **23** | **Passed in separate test runs** |

### Latest Verified Results

- Initial automated test suite: 11 passed in 0.94 seconds.
- Segmentation testing: 3 passed in 0.08 seconds.
- Regression testing: 14 passed in 1.22 seconds.
- Regression testing after configuration validation: 14 passed in 48.63 seconds.
- Segmentation and configuration validation testing: 12 passed in 0.10 seconds.

The complete updated suite of 23 test cases has not yet been executed together.

The OCR engine, JSON storage, and integrated OCR pipeline have been manually verified.

Automated OCR testing using mocked model predictions is the next development task.

Tests use synthetic data, temporary files where appropriate, and isolated test environments to avoid dependencies on private examination documents.

### Run All Tests

```bash
python -m pytest tests/ -v
```

### Run Segmentation and Configuration Tests

```bash
python -m pytest tests/test_answer_segmenter.py -v
```

## Quantitative Evaluation Plan

The project will introduce quantitative evaluation before relying on OCR output for automated grading.

### OCR Recognition Evaluation

A pilot dataset of approximately 10–20 ground-truth pages is planned.

The dataset will include:

- Synthetic text rendered using handwriting-style fonts.
- Controlled image augmentations.
- Authorized or self-written handwritten samples.
- Manually verified ground-truth transcriptions.

Synthetic and real handwritten results will be reported separately because synthetic handwriting does not fully represent natural handwritten examination answers.

Where possible, evaluation samples will be separated by writer or style to reduce data leakage.

### Recognition Metrics

- Character Error Rate (CER).
- Word Error Rate (WER).
- Critical technical terminology recognition errors.
- Question identifier recognition errors.

### Confidence Analysis

Recognition confidence will be compared against actual recognition errors.

The analysis will investigate:

- Whether lower-confidence regions contain more recognition errors.
- Whether high-confidence incorrect predictions occur.
- Appropriate confidence thresholds for faculty review.
- Precision and recall of error-flagging thresholds.

Threshold selection and evaluation should use separate samples where feasible.

Recognition confidence will not automatically be interpreted as recognition accuracy.

### Grading Evaluation

Future suggested marks will be compared against human-assigned marks using authorized evaluation samples.

Potential metrics include:

- Mean Absolute Error in marks.
- Exact marks agreement.
- Agreement within an acceptable marks tolerance.
- Overmarking and undermarking frequency.
- Faculty override rate.

No quantitative OCR accuracy or grading accuracy results have been established yet.

## Data Privacy and Academic Responsibility

The project prioritizes responsible handling of examination documents and student information.

- Real student answer sheets must not be published in the public repository.
- Personally identifiable student information must be protected.
- Real examination documents require appropriate authorization before use.
- Automated tests must use synthetic data.
- Sensitive local files and generated outputs must remain outside version control.
- API credentials must not be hardcoded or committed.
- Environment variables and ignored `.env` files should be used when external services are introduced.
- Student identity must remain separate from answer evaluation.
- External AI services must not receive unauthorized student information.
- AI-generated evaluation must remain subject to faculty review.

## Development Approach

The project follows an iterative, evidence-based development approach focused on building a functional Minimum Viable Product before introducing advanced features and optimizations.

The current development strategy prioritizes measurable OCR performance, a limited end-to-end evaluation workflow, and faculty-reviewed results.

Engineering decisions are guided by practical experiments, observed results, current requirements, and maintainability.

### Engineering Principles

- Modular programming.
- Object-oriented programming where appropriate.
- DRY — Don't Repeat Yourself.
- Single Responsibility Principle.
- YAGNI — You Aren't Gonna Need It.
- Separation of concerns.
- Fail-fast validation.
- Exception handling.
- Resource management.
- Model reuse.
- Raw data preservation.
- Evidence-based technology selection.
- Automated testing and regression testing.
- Meaningful and incremental Git commits.
- Human-in-the-loop evaluation.

### Recent Architecture Decisions

- Preserve original images as the default OCR input.
- Avoid mandatory image transformations without evidence of consistent improvement.
- Reuse a single initialized OCR model across document pages.
- Preserve text, confidence scores, polygons, and bounding boxes.
- Store OCR results using structured JSON.
- Avoid destructive text cleaning and unnecessary spelling correction.
- Introduce targeted text normalization only when practically required.
- Use examination-aware question segmentation.
- Maintain examination details, reference answers, and marking rubrics within a single JSON configuration for the MVP.
- Evaluate recognition quality before relying on OCR for automated grading.
- Maintain a consistent OCR representation for potential alternative engines.
- Use sentence embeddings and cosine similarity as an experimental evaluation baseline.
- Validate suggested marks against human-assigned marks.
- Use Streamlit for the initial faculty review interface.
- Maintain mandatory faculty supervision for final marks.
- Defer premature optimization and unnecessary architectural complexity.

## Identified Limitations

- Handwritten character and word recognition errors.
- Missing or incorrectly recognized technical terminology.
- Limited quantitative OCR evaluation.
- Potential inconsistencies in OCR reading order.
- Unverified alignment between OCR coordinates and original images.
- Incomplete recognition of handwritten diagram labels.
- Inability of text OCR alone to interpret diagram structures.
- Limited question marker recognition.
- Potential incorrect grouping of ambiguous answer fragments.
- Lack of automatic header and footer identification.
- Lack of automatic student identification.
- Limited examination-pattern support.
- Filename-based output collisions.
- Pending automated OCR integration tests.
- Pending semantic evaluation and grading validation.
- Pending faculty review interface.

These limitations define the boundaries of the current implementation and will guide future development.

## Development Roadmap

### Phase 1 — Document Processing and OCR

- [x] PDF loading and validation
- [x] Multi-page PDF-to-image conversion
- [x] Image validation and loading
- [x] Comparative image preprocessing experiments
- [x] Default OCR input strategy selection
- [x] Reusable object-oriented OCR engine
- [x] Single model initialization and reuse
- [x] Structured region-level OCR extraction
- [x] Recognition confidence preservation
- [x] Polygon and bounding box preservation
- [x] Page-level OCR representation
- [x] Multi-page OCR processing
- [x] Manual OCR engine verification
- [x] Raw OCR JSON storage
- [x] End-to-end PDF-to-OCR integration
- [x] Manual image-to-JSON verification
- [x] Manual multi-page PDF-to-JSON verification
- [ ] Automated OCR engine tests using mocked predictions
- [ ] Automated OCR pipeline integration tests
- [ ] Complete regression testing

### Phase 2 — Quantitative OCR Evaluation

- [ ] Prepare a pilot dataset of 10–20 ground-truth pages
- [ ] Generate synthetic handwriting-style samples
- [ ] Introduce controlled image augmentations
- [ ] Prepare authorized or self-written handwritten samples
- [ ] Create manually verified ground-truth transcriptions
- [ ] Separate evaluation samples by writer or style
- [ ] Implement Character Error Rate calculation using jiwer
- [ ] Implement Word Error Rate calculation using jiwer
- [ ] Analyze recognition confidence against actual OCR errors
- [ ] Evaluate review thresholds using precision and recall
- [ ] Identify critical technical terminology recognition errors
- [ ] Evaluate question identifier recognition
- [ ] Report synthetic and real handwritten results separately
- [ ] Evaluate alternative OCR engines if justified by results

### Phase 3 — Examination Configuration and Answer Segmentation

- [x] Central examination configuration JSON
- [x] Question identifier detection
- [x] Question identifier standardization
- [x] Examination-aware answer segmentation
- [x] Numbered point preservation
- [x] Consecutive cross-page answer continuation
- [x] Repeated answer fragment preservation
- [x] Invalid question identifier handling
- [x] Unassigned region preservation
- [x] Source region metadata preservation
- [x] Examination configuration validation
- [x] Duplicate question identifier validation
- [x] Maximum marks validation
- [x] Total examination marks consistency validation
- [x] Automated segmentation tests
- [x] Automated configuration validation tests
- [ ] Real handwritten multi-question segmentation verification
- [ ] Review segmentation limitations using OCR evaluation results
- [ ] Verify fixed-template question identification
- [ ] Targeted text normalization where necessary
- [ ] Header and footer handling
- [ ] Student roll number and document metadata management
- [ ] Ambiguous answer mapping review mechanism

### Phase 4 — Reference Answers and Semantic Evaluation

- [ ] Faculty-approved reference answer management
- [ ] Concept-based marking rubric management
- [ ] Reference answer and rubric validation
- [ ] Sentence embedding generation
- [ ] Cosine similarity evaluation baseline
- [ ] Question-level semantic comparison
- [ ] Concept-level evaluation
- [ ] Contradiction and negation handling
- [ ] Concept-based partial marking
- [ ] Maximum marks enforcement
- [ ] Duplicate credit prevention
- [ ] Suggested marks generation
- [ ] Explainable evaluation feedback
- [ ] Uncertain evaluation identification
- [ ] Comparison against human-assigned marks
- [ ] Quantitative grading agreement evaluation

### Phase 5 — Faculty Review and MVP Integration

- [ ] Streamlit-based faculty review interface
- [ ] Examination configuration interface
- [ ] Answer sheet upload
- [ ] Original answer and extracted text visualization
- [ ] Question-wise answer review
- [ ] Reference answer and rubric visualization
- [ ] Question-wise suggested marks
- [ ] Evaluation feedback visualization
- [ ] Uncertainty and manual review flags
- [ ] Faculty marks modification
- [ ] Faculty approval and finalization
- [ ] Final result generation
- [ ] End-to-end MVP integration
- [ ] Functional and regression testing
- [ ] Documented evaluation results
- [ ] Final MVP documentation

## Deferred Enhancements

The following features are intentionally deferred until the core MVP is functional and evaluated.

- [ ] Advanced OCR detection evaluation
- [ ] Intersection over Union (IoU)
- [ ] Text detection precision, recall, and F1 Score
- [ ] Advanced spatial segmentation
- [ ] Complex answer continuation detection
- [ ] Crossed-out answer detection
- [ ] Automatic question paper interpretation
- [ ] Automatic rubric generation with faculty approval
- [ ] Optional and alternative question handling
- [ ] Faculty-specific marking preferences
- [ ] Mathematical expression recognition
- [ ] Numerical answer evaluation
- [ ] Diagram and flowchart interpretation
- [ ] OCR caching using image hashing
- [ ] Unique document identifiers
- [ ] Advanced metadata management
- [ ] Database integration
- [ ] Full stack web application
- [ ] Cloud deployment
- [ ] Large-scale institutional deployment
- [ ] Verified faculty feedback-based system improvement

## Project Status

**Under active development — Iteration 1: Core MVP Pipeline**

### Completed Milestones

- Functional document processing pipeline.
- Reusable handwritten text recognition engine.
- Structured OCR JSON storage.
- End-to-end PDF and image OCR integration.
- Basic examination-aware answer segmentation.
- Examination configuration validation.
- 23 automated test cases verified through separate test runs.

### Current Development Checkpoint

Automated OCR testing using mocked model predictions, followed by quantitative OCR recognition and confidence evaluation.

### Upcoming Milestones

- Measurable OCR recognition performance.
- Real handwritten answer segmentation verification.
- Reference answer and rubric management.
- Semantic evaluation baseline.
- Human-assigned marks comparison.
- Faculty-reviewed end-to-end MVP.

**Last updated: 12 December 2026**
