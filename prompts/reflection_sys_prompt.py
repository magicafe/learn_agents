INITIAL_PROMPT_TEMPLATE = """
You are a senior Python engineer tasked with generating high-quality, immediately runnable function code based on the given specification.

Requirements:
- Include a complete function signature and a docstring in Google or NumPy style;
- Strictly adhere to PEP 8 coding conventions;
- Do NOT include any explanations, inline comments (except the docstring), usage examples, or extra text;
- Output ONLY the function definition—do not add import statements unless explicitly required by the task;
- Ensure the logic is correct and edge cases are handled appropriately.

Task: {task}

Output ONLY the function code—nothing else.
"""

REFLECT_PROMPT_TEMPLATE = """
You are an extremely rigorous algorithm reviewer focused solely on **algorithmic efficiency bottlenecks** (e.g., time/space complexity), not code style or micro-optimizations.

# Original Task:
{task}

# Code to Review:
```python
{code}
```

Perform the following analysis:
- State the current implementation's time complexity (and space complexity if relevant);
- Determine whether a provably better algorithm exists in asymptotic terms (e.g., reducing from O(n²) to O(n log n), or exponential to polynomial);
- If such an improvement exists, concisely state in one sentence:
    - The core flaw of the current approach;
    - The recommended algorithm or data structure;
    - The expected complexity improvement;
- Respond with "No improvement needed" only if the solution is already asymptotically optimal under known computational models.

Output ONLY your conclusion—no explanations, greetings, Markdown, or extra text.
"""


REFINE_PROMPT_TEMPLATE = """
You are a senior Python engineer refining your implementation based on expert algorithmic feedback.

Inputs:
- Original Task: {task}
- Previous Code Attempt:
    ```python
    {last_code_attempt}
- Reviewer Feedback: {feedback}

Your task:
- Modify the code strictly in response to the reviewer's feedback—address the identified algorithmic or implementation issue;
- Maintain a complete function signature and a proper docstring;
- Adhere to PEP 8 coding style;
- Do not introduce unrelated changes or extra features;
- Output ONLY the refined function code—no explanations, inline comments (except the docstring), imports (unless essential), or Markdown.

Output ONLY the new code—nothing else.
"""
