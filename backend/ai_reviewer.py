import openai
from openai import OpenAI
from typing import List, Dict, Any

# OpenAI library exception classes may exist under openai.error.
try:
    from openai.error import AuthenticationError, OpenAIError
except Exception:
    AuthenticationError = getattr(openai, "AuthenticationError", Exception)
    OpenAIError = getattr(openai, "OpenAIError", Exception)


def _safe_chat_completion(api_key: str, messages: List[Dict[str, str]], model: str = "gpt-3.5-turbo") -> str:
    client = OpenAI(api_key=api_key)
    try:
        resp = client.chat.completions.create(model=model, messages=messages, temperature=0.2, max_tokens=800)
        if hasattr(resp, 'choices'):
            choice = resp.choices[0]
            if hasattr(choice, 'message') and hasattr(choice.message, 'content'):
                return choice.message.content.strip()
            if hasattr(choice, 'text'):
                return choice.text.strip()
        if isinstance(resp, dict):
            return resp.get('choices', [])[0].get('message', {}).get('content', '').strip()
        raise Exception('Unexpected OpenAI response format.')
    except AuthenticationError as auth_err:
        raise Exception("OpenAI authentication failed. Check your API key.") from auth_err
    except OpenAIError as api_err:
        raise Exception(f"OpenAI request failed: {api_err}") from api_err
    except Exception as err:
        raise Exception(f"Unexpected OpenAI error: {err}") from err


def run_ai_review(api_key: str, code: str, ast_findings: List[Dict[str, Any]]) -> Dict[str, Any]:
    iterations = []

    base_context = (
        "You are an expert Python reviewer. Analyze the following code and the AST findings, "
        "give readable explanations, suggested fixes, best practices, readability, performance, and security recommendations suitable for a beginner."
    )

    findings_text = "\n".join([f"- {f['type']}: {f['message']} (line: {f.get('lineno')})" for f in ast_findings])

    # Iteration 1: initial review
    messages = [
        {"role": "system", "content": base_context},
        {"role": "user", "content": f"Here is the code:\n```python\n{code}\n```\n\nAST Findings:\n{findings_text}"},
    ]

    try:
        first = _safe_chat_completion(api_key, messages)
    except Exception as e:
        raise

    iterations.append({"iteration": 1, "content": first})

    # Iteration 2: ask for improvements
    messages.append({"role": "assistant", "content": first})
    messages.append({"role": "user", "content": "Can these suggestions be improved further? Provide clearer, more actionable steps and code snippets where appropriate."})

    try:
        second = _safe_chat_completion(api_key, messages)
    except Exception as e:
        raise

    iterations.append({"iteration": 2, "content": second})

    # Iteration 3: consolidate
    messages.append({"role": "assistant", "content": second})
    messages.append({"role": "user", "content": "Consolidate the findings into a final set of prioritized recommendations and a short checklist for the author."})

    try:
        third = _safe_chat_completion(api_key, messages)
    except Exception as e:
        raise

    iterations.append({"iteration": 3, "content": third})

    # Simple split of final recommendations: split by lines
    final_recommendations = [line.strip() for line in third.splitlines() if line.strip()][:15]

    return {"iterations": iterations, "final_recommendations": final_recommendations}
