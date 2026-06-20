import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def get_fixed_code(code, error):
    prompt = f"""
    Fix the following Python code.

    Code:
    {code}

    Error:
    {error}

    Return ONLY the corrected Python code.
    """

    response = llm.invoke(prompt)
    return response.content