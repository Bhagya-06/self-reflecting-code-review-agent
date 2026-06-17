# AI Python Code Reviewer

This project is a beginner-friendly web application that analyzes Python code using Python's AST and the OpenAI API to provide explanations, fixes, and recommendations.

Project structure:

- backend/: FastAPI backend with AST analysis and OpenAI integration
- frontend/: Vite + React frontend

## Requirements

- Python 3.10+
- Node 18+

## Backend Setup

1. Open a terminal and navigate to `backend/`.
2. Create a virtual environment and activate it.

Windows (PowerShell):
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. Run the backend:
```
uvicorn main:app --reload --port 8000
```

## Frontend Setup

1. Open a terminal and navigate to `frontend/`.
2. Install dependencies and run dev server:
```
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

## Usage

1. Paste or load the sample Python code in the editor.
2. Enter your OpenAI API key in the password field (it is sent only to the backend request).
3. Click "Review Code".

## API

POST `/review` - accepts JSON:

```
{
  "code": "...",
  "api_key": "sk-..."
}
```

Response contains `summary`, `syntax_errors`, `ast_findings`, `iterations`, and `final_recommendations`.

## Sample Code

```
def divide(a,b=[]):
    try:
        return eval(input())
    except:
        pass
```