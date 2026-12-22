# AI Resume Information Extractor

An AI-powered application that extracts structured candidate information from PDF and DOCX resumes using Google Gemini, LangChain, Pydantic, and Streamlit.

## Project Overview

Manually reviewing resumes and extracting candidate information can be time-consuming. This application automates the process by using an LLM to identify important information and return it in a structured JSON format.

## Features

- Upload resumes in PDF and DOCX formats.
- Extract candidate name, email, and phone number.
- Identify explicitly mentioned technical and professional skills.
- Extract documented employment and internship periods.
- Calculate total experience in years from extracted employment periods.
- Display structured JSON output.
- Download extracted information as a JSON file.
- Dockerized application for consistent deployment.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | AI-powered information extraction |
| LangChain | LLM integration and prompt management |
| Pydantic | Structured output validation |
| PyPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Streamlit | User interface |
| Docker | Containerization |

## Project Structure

```text
AI-Resume-Information-Extractor/
│
├── app/
│   ├── __init__.py
│   ├── extractor.py
│   ├── llm_extractor.py
│   ├── prompts.py
│   ├── schemas.py
│   └── ui.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/raviguna901/AI-Resume-Information-Extractor.git
cd AI-Resume-Information-Extractor
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Never commit your `.env` file or expose your API key.

### 5. Run the Application

```bash
python -m streamlit run app/ui.py
```

Open the application at:

```text
http://localhost:8501
```

## Docker Deployment

### 1. Build the Docker Image

```bash
docker build -t ai-resume-extractor:v1 .
```

### 2. Run the Container

```bash
docker run -d \
  --name resume-extractor \
  -p 8502:8501 \
  --env-file .env \
  ai-resume-extractor:v1
```

### 3. Access the Application

```text
http://localhost:8502
```

### 4. Useful Docker Commands

Stop the container:

```bash
docker stop resume-extractor
```

Start the container:

```bash
docker start resume-extractor
```

View running containers:

```bash
docker ps
```

View container logs:

```bash
docker logs resume-extractor
```

## Output Format

The application returns structured JSON similar to:

```json
{
  "name": "Candidate Name",
  "email": "candidate@example.com",
  "phone": "9876543210",
  "skills": [
    "Python",
    "Machine Learning",
    "SQL",
    "Data Analysis"
  ],
  "total_experience_years": 0.67
}
```

The values above are illustrative. Actual output depends on the uploaded resume.

## How It Works

1. The user uploads a PDF or DOCX resume.
2. The application extracts readable text using PyPDF or python-docx.
3. The extracted text is passed to Google Gemini through LangChain.
4. Gemini identifies candidate details, skills, and employment periods.
5. Pydantic validates the structured response.
6. Python calculates total experience from the extracted employment periods.
7. Streamlit displays the extracted information and provides JSON download.

## Limitations

- The application extracts text from PDF and DOCX files; scanned PDFs may require OCR.
- Extraction accuracy depends on resume formatting and the LLM response.
- Experience calculation currently sums employment periods and does not merge overlapping periods.
- Extracted information should be reviewed before being used in recruitment decisions.

## Future Improvements

- Add OCR support for scanned resumes.
- Add overlapping employment-period handling.
- Implement a FastAPI backend.
- Add batch resume processing.
- Add candidate ranking and job-description matching.
- Add automated testing and cloud deployment.

## Author

**Ravi Guna**

GitHub: [@raviguna901](https://github.com/raviguna901)

---

If you find this project useful, consider giving the repository a star.
