# 🤖 Notebook AI Agent

An AI-powered command-line assistant to:

- 📊 Summarize Jupyter Notebooks (`.ipynb`)
- 📄 Convert Notebooks to PDF
- ⚡ Use natural language commands

Built using **Python + LangChain + Ollama + uv environment**.

---

## 🚀 Features

- AI-based notebook summarization
- Works with local `.ipynb` files
- Convert notebooks to PDF (multiple strategies)
- Chat-based CLI interface
- Tool-based architecture with LangChain agents

---

## 🏗️ Project Structure


nb-agent/
├── pyproject.toml
├── README.md
├── main.py # CLI interface
├── agent.py # Agent setup
├── tools/
│ └── notebook_tools.py
└── notebooks/ # Sample notebooks


---

## ⚙️ Requirements

- Python 3.11+
- uv package manager
- Ollama installed and running

---

## 📦 Installation

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd nb-agent


Create environment
uv venv
uv sync


Install dependencies
uv add langchain langchain-core langchain-community langchain-ollama
uv add nbformat nbconvert pypandoc


Start Ollama
ollama run qwen2.5:3b


▶️ Run the Agent
uv run main.py

You will see:

Notebook AI Agent (type 'quit' to exit)
💬 Usage Examples
Summarize Notebook
summarize this file: C:\path\to\notebook.ipynb
Convert Notebook to PDF
convert this notebook to pdf: C:\path\to\notebook.ipynb

✅ If a PDF engine is available, a PDF is created.
⚠️ Otherwise, a Markdown (.md) version of the notebook is generated.

📄 PDF Conversion Notes
WebPDF (Chromium-based): No LaTeX required, may fail on some Windows systems
Classic PDF (LaTeX): Requires Pandoc + MiKTeX
Recommended: HTML → PDF conversion if other methods fail


⚠️ Known Issues & Troubleshooting
Issue	Solution
WebPDF fails	Use fallback (Markdown → PDF)
Pandoc missing	Install Pandoc
LaTeX missing	Install MiKTeX
Wrong file path	Use full absolute path
Notebook errors	Ensure .ipynb cells are valid


👨‍💻 Tech Stack
Python 3.11
LangChain + LangChain-Core
Ollama (LLM engine)
nbconvert / nbformat
uv package manager


🚀 Future Improvements
🌐 Web interface (Streamlit / React)
🧠 Per-cell analysis + summaries
📥 Downloadable PDFs
🔌 VS Code extension
📊 Visualization summaries


🙌 Acknowledgements
LangChain
Ollama
Jupyter


⭐ Support

If you find this project useful, consider starring the repo ⭐

