from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request
from pydantic import ValidationError
from typing import List

from schemas import ReviewRequest
from ast_analyzer import analyze_code
from ai_reviewer import run_ai_review

app = FastAPI(title="AI Python Code Reviewer")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/review")
async def review(req: ReviewRequest):
    code = req.code
    api_key = req.api_key

    if not code.strip():
        raise HTTPException(status_code=400, detail="Code cannot be empty.")

    if not api_key or len(api_key) < 10:
        raise HTTPException(status_code=400, detail="API key missing or too short.")

    # AST analysis
    try:
        analysis = analyze_code(code)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AST analysis failed: {e}")

    syntax_errors = analysis.get("syntax_errors", [])
    ast_findings = analysis.get("ast_findings", [])

    # If syntax error, still return and skip AI to save API usage
    iterations = []
    final_recommendations: List[str] = []

    if not syntax_errors:
        try:
            ai_result = run_ai_review(api_key, code, ast_findings)
            iterations = ai_result.get("iterations", [])
            final_recommendations = ai_result.get("final_recommendations", [])
        except Exception as e:
            # Handle OpenAI errors gracefully
            raise HTTPException(status_code=502, detail=f"AI review failed: {e}")

    summary = {
        "total_issues": len(syntax_errors) + len(ast_findings),
        "syntax_errors": len(syntax_errors),
        "ast_findings": len(ast_findings),
    }

    return {
        "summary": summary,
        "syntax_errors": syntax_errors,
        "ast_findings": ast_findings,
        "iterations": iterations,
        "final_recommendations": final_recommendations,
    }
