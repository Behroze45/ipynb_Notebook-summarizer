from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langchain_core.tools import tool

import nbformat
from nbconvert import MarkdownExporter
import os
import subprocess
import shutil

import warnings
# Suppress MissingIDFieldWarning globally
warnings.filterwarnings("ignore", category=nbformat.validator.MissingIDFieldWarning)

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
def notebook_to_pdf_or_md(path: str) -> str:
    """
    Convert a Jupyter Notebook to PDF if a PDF engine is installed.
    If not, fall back to generating a Markdown file.

    Returns the path of the created file or an error message.
    """
    try:
        path = os.path.abspath(path)
        if not os.path.exists(path):
            return f"❌ Notebook file not found: {path}"

        # Load notebook safely, suppress MissingID warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", nbformat.validator.MissingIDFieldWarning)
            nb = nbformat.read(path, as_version=4)
            try:
                nb.normalize()
            except Exception:
                # Ignore normalize errors, proceed anyway
                pass

        # Convert to Markdown
        exporter = MarkdownExporter()
        body, _ = exporter.from_notebook_node(nb)

        if not body.strip():
            return "❌ Notebook seems empty or could not be converted to Markdown."

        md_path = path.replace(".ipynb", ".md")
        pdf_path = path.replace(".ipynb", ".pdf")

        # Save Markdown
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(body)

        # Check for PDF engines
        pdf_engine = None
        if shutil.which("wkhtmltopdf"):
            pdf_engine = "wkhtmltopdf"
        elif shutil.which("xelatex"):
            pdf_engine = "xelatex"
        elif shutil.which("lualatex"):
            pdf_engine = "lualatex"

        # Try PDF conversion if engine is available
        if pdf_engine:
            result = subprocess.run(
                ["pandoc", md_path, "-o", pdf_path, f"--pdf-engine={pdf_engine}"],
                capture_output=True,
                text=True
            )
            if result.returncode == 0 and os.path.exists(pdf_path):
                return f"✅ PDF created successfully!\n📂 File: {pdf_path}"
            else:
                return (
                    f"⚠️ PDF generation failed, but Markdown created.\n"
                    f"PDF Engine: {pdf_engine}\n"
                    f"Markdown File: {md_path}\n"
                    f"Error: {result.stderr}"
                )

        # No PDF engine, return Markdown
        return f"ℹ️ PDF engine not found. Markdown file created:\n📂 {md_path}"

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
        tools=[summarize_notebook_from_path, notebook_to_pdf_or_md],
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