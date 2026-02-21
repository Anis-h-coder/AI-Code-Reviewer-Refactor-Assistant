import ollama
import re

# ---------------- AI REFACTOR ----------------
def ai_refactor(code):

    prompt = f"""
Explain improvements briefly.
Then provide ONLY the fully refactored Python code inside ```python block.

Code:
{code}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}],
    )

    content = response["message"]["content"]

    match = re.search(r"```python(.*?)```", content, re.DOTALL)

    refactored_code = match.group(1).strip() if match else content.strip()
    explanation = content.split("```python")[0].strip()

    return explanation, refactored_code


# ---------------- AI BUG DETECTION ----------------
def ai_bug_detection(code):

    prompt = f"""
You are a senior Python code reviewer.

Find potential bugs in this code.

Return bullet points in this format:

- Bug Type:
- Severity: (Critical / High / Medium / Low)
- Line (if possible):
- Explanation:
- Suggested Fix:

Code:
{code}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}],
    )

    return response["message"]["content"]


# ---------------- AI SYNTAX FIX ----------------
def ai_fix_syntax(code):

    prompt = f"""
The following Python code has a syntax error.
Fix ONLY the syntax.
Do not change logic.
Return only valid Python code inside ```python block.

Code:
{code}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}],
    )

    content = response["message"]["content"]

    match = re.search(r"```python(.*?)```", content, re.DOTALL)

    return match.group(1).strip() if match else content.strip()