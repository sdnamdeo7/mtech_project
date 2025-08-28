# LLM running code for code correction
# import required Libraries
import os
import json
from google import genai
from google.genai.types import ( # type: ignore
    HttpOptions,
    Tool,
    ToolCodeExecution,
    GenerateContentConfig,
)

# setting up the environment
# %env GOOGLE_CLOUD_PROJECT=bits-final-project-466512
# %env GOOGLE_CLOUD_LOCATION=global
# %env GOOGLE_GENAI_USE_VERTEXAI=True
os.environ["GOOGLE_CLOUD_PROJECT"] = "bits-final-project-466512"
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"


client = genai.Client(http_options=HttpOptions(api_version="v1"))
model_id = "gemini-2.5-flash"

# sample_code=input("enter the code:")
sample_code = "import pands as pd x=4 y=5 z=xy;"

def get_prompt(sample_code):
    prompt = f"""
    You are a Python code reviewer.

    Your task:
    1. Identify bad coding practices or anti-patterns in the given code.
    2. Detect any logical flaws or unintended behavior.
    3. Provide a corrected, ready-to-run version of the pyhton code, removing any unwanted imports or unused code.

    Output Format:
    Return the result as a valid JSON object with the following keys only:
    {{
    "Bad_coding": [...],
    "flaws": [...],
    "improved_code": "..."
    }}

    ⚠️ Rules:
    - Do NOT include ;,Markdown formatting, explanations, or backticks.
    - improved_code must be plain runnable Python code (no \\n or \\ escapes).
    - Ensure JSON is properly formatted so it can be parsed directly.

    Here is the code to check:
    {sample_code}
    """
    return prompt


def get_reposnse(sample_code):
    prompt = get_prompt(sample_code)
    code_execution_tool = Tool(code_execution=ToolCodeExecution())
    response = client.models.generate_content(
        model=model_id,
        contents = prompt,
        config=GenerateContentConfig(
            tools=[code_execution_tool],
            temperature=0,
        ),
    )
    return response.text

if __name__ == "__main__":
    json.loads(get_reposnse(sample_code))

