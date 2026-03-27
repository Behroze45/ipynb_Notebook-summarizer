from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_core.tools import tool

import nbformat
import subprocess


# ✅ TOOL 1 — Summarize Notebook (LOAD + SUMMARIZE in one tool)
@tool
def summarize_notebook_from_path(path: str) -> str:
    """
    Use this tool when the user asks to summarize a Jupyter notebook.
    Input must be a full file path to a .ipynb file.
    """
    try:
        print("TOOL CALLED: summarize")  # debug

        with open(path, "r", encoding="utf-8") as f:
            nb = nbformat.read(f, as_version=4)

        content = []
        for cell in nb.cells:
            content.append(cell.source)

        full_text = "\n".join(content)

        llm = ChatOllama(model="qwen2.5:3b", temperature=0.3)

        prompt = f"""
        Summarize this notebook clearly:

        - Objective
        - Steps
        - Key techniques
        - Final result

        Notebook content:
        {full_text[:8000]}
        """

        return llm.invoke(prompt).content

    except Exception as e:
        return f"Error summarizing notebook: {e}"


@tool
def notebook_to_pdf(path: str) -> str:
    """
    Convert a Jupyter notebook to PDF safely on Windows.
    Tries webpdf first; falls back to classic PDF if webpdf fails.
    Input: Full path to .ipynb file
    Output: Returns PDF path or error message.
    """
    import subprocess
    import os

    pdf_path = path.replace(".ipynb", ".pdf")

    try:
        print("TOOL CALLED: pdf (webpdf)")

        # First try webpdf
        result = subprocess.run(
            ["jupyter", "nbconvert", "--to", "webpdf", path],
            capture_output=True,
            text=True
        )
        if result.returncode == 0 and os.path.exists(pdf_path):
            return f"✅ PDF created successfully via webpdf!\n📂 File: {pdf_path}"
        else:
            # Fallback to standard PDF (LaTeX)
            print("⚠️ WebPDF failed, trying classic PDF (LaTeX required)...")
            result = subprocess.run(
                ["jupyter", "nbconvert", "--to", "pdf", path],
                capture_output=True,
                text=True
            )
            if result.returncode == 0 and os.path.exists(pdf_path):
                return f"✅ PDF created successfully via classic PDF!\n📂 File: {pdf_path}"
            else:
                return f"❌ Failed to convert notebook. Error:\n{result.stderr}"

    except Exception as e:
        return f"❌ Exception occurred: {e}"
    
    
# 🤖 AGENT
def create_notebook_agent():
    llm = ChatOllama(
        model="qwen2.5:3b",
        temperature=0.5
    )

    agent = create_agent(
        model=llm,
        tools=[summarize_notebook_from_path, notebook_to_pdf],
        system_prompt="""
        You are a Notebook Assistant.

        STRICT RULES:
        - If user mentions '.ipynb' → ALWAYS use a tool
        - NEVER ask user for content
        - NEVER answer from your own knowledge

        If user asks to summarize → use summarize_notebook_from_path
        If user asks for PDF → use notebook_to_pdf
        """,
    )

    return agent