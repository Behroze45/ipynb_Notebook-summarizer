import nbformat
import subprocess
from langchain_core.tools import tool


@tool
def load_notebook(path: str) -> str:
    """Load a Jupyter notebook and return content."""
    with open(path, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    content = []
    for cell in nb.cells:
        if cell.cell_type == "markdown":
            content.append(cell.source)
        elif cell.cell_type == "code":
            content.append(cell.source)

    return "\n\n".join(content)


@tool
def notebook_to_pdf(path: str) -> str:
    """Convert notebook to PDF."""
    subprocess.run(["jupyter", "nbconvert", "--to", "pdf", path], check=True)
    return "PDF created successfully!"