# AI Resume Matcher

An AI-powered resume parsing and job matching system that extracts structured information from resumes and compares candidate qualifications against a given job description using Large Language Models.

## Features

- AI-powered resume parsing
- PDF and DOCX document support
- Structured job description extraction
- Candidate skill matching
- Identification of missing skills
- Experience and education analysis
- AI-generated compatibility scores
- Batch resume processing
- Candidate ranking
- Pydantic-based data validation
- Secure API key management

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM inference |
| GPT-OSS-120B | Language model |
| Pydantic | Structured data validation |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| python-dotenv | Environment variable management |
| UV | Dependency and environment management |

## How It Works

```text
Job Description
       |
       v
AI Job Description Parser
       |
       v
Structured Job Requirements

PDF / DOCX Resumes
       |
       v
Document Text Extraction
       |
       v
AI Resume Parser
       |
       v
Pydantic Validation
       |
       v
Resume and Job Comparison
       |
       v
Compatibility Score
       |
       v
Candidate Ranking
```

## Installation

Install the project dependencies:

```bash
uv sync
```

Create a `.env` file using `.env.example` as a reference.

```env
GROQ_API_KEY=your_api_key_here
```

Place your PDF or DOCX resumes inside the `resumes` folder.

## Usage

Run the application:

```bash
uv run resume_parser.py
```

## Learning Objectives

This project demonstrates practical AI engineering concepts, including:

- LLM API integration
- Prompt engineering
- Structured JSON outputs
- Schema generation
- Data validation
- Document processing
- AI-powered information extraction
- Python automation

## Future Improvements

- Interactive web interface
- Custom job description input
- Improved scoring methodology
- Downloadable analysis reports
- Error handling and API retries
- Fairness and accuracy evaluation

## Disclaimer

This project is an educational prototype. AI-generated compatibility scores may contain inaccuracies or biases and should not be used as the sole basis for employment decisions.