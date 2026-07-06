# Documentation Compliance Agent

## Project Overview

The Documentation Compliance Agent is an AI-powered application that automatically compares a website's user interface with its official documentation and identifies compliance issues.

The system extracts documentation from a PDF, captures website screenshots, extracts UI text, retrieves relevant documentation using Retrieval-Augmented Generation (RAG), compares the UI with the documentation using Groq LLM, and generates a compliance report.

---

## Features

- Parse documentation PDF
- Automated website login using Playwright
- Automatic screenshot capture
- UI text extraction
- RAG-based document retrieval using FAISS
- AI-powered compliance comparison using Groq
- Automatic Markdown compliance report generation

---

## Technologies Used

- Python 3
- Playwright
- PyPDF
- LangChain
- FAISS
- HuggingFace Embeddings
- Groq API
- JSON
- Markdown

---

## Project Structure

```
DocumentationComplianceAgent/

├── agent/
│   └── comparator.py
│
├── data/
│   └── guidelines.pdf
│
├── extractor/
│   ├── scraper.py
│   └── ui_extractor.py
│
├── output/
│   ├── ui_data.json
│   └── comparison_results.json
│
├── parser/
│   └── pdf_parser.py
│
├── rag/
│   └── embeddings.py
│
├── report/
│   ├── report.md
│   └── report_generator.py
│
├── screenshots/
│
├── vectorstore/
│
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate to the project

```bash
cd DocumentationComplianceAgent
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers

```bash
playwright install
```

---

## Configuration

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Place the documentation PDF inside the `data` folder as:

```
guidelines.pdf
```

---

## Running the Project

Run the complete application

```bash
python main.py
```

---

## Output

The application generates:

- Extracted UI JSON
- Website screenshots
- FAISS vector database
- Comparison results
- Markdown compliance report

---

## Sample Report

The generated report contains:

- Total compliance checks
- Compliant items
- Non-compliant items
- Expected values
- Actual values
- AI reasoning

---

## Future Improvements

- Export reports as PDF
- Interactive dashboard
- Multi-language support
- Multiple website support
- Real-time compliance monitoring
- Improved duplicate detection
- Richer discrepancy analysis

---

## Author

**Supriya Bugadikatti**

Computer Science and Engineering Student

Documentation Compliance Agent Project