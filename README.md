# 🤖 Notebook AI Agent

An AI-powered command-line assistant that can:

* 📊 Summarize Jupyter Notebooks (`.ipynb`)
* 📄 Convert Notebooks to PDF
* ⚡ Use natural language commands (chatbot style)

Built using **LangChain + Ollama + Python (uv environment)**.

---

## 🚀 Features

* 🧠 AI-based notebook summarization
* 📂 Works with local `.ipynb` files
* 📄 Convert notebooks to PDF (multiple strategies supported)
* 💬 Chat-based interface (just type your request)
* 🛠️ Tool-based architecture using LangChain Agents

---

## 🏗️ Project Structure

```
nb-agent/
│
├── pyproject.toml
├── README.md
│
├── main.py          # CLI interface
├── agent.py         # Agent setup
├── tools/
│   ├── notebook_tools.py
│
└── notebooks/           # Sample notebooks
```

---

## ⚙️ Requirements

* Python **3.11.14**
* uv package manager
* Ollama installed and running

---

## 📦 Installation

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd nb-agent
```

---

### 2️⃣ Create environment using uv

```bash
uv venv
uv sync
```

---

### 3️⃣ Install dependencies

```bash
uv add langchain langchain-core langchain-community langchain-ollama
uv add nbformat nbconvert pypandoc
```

---

### 4️⃣ Setup Ollama

Make sure Ollama is running:

```bash
ollama run qwen2.5:3b
```

---

## ▶️ Run the Agent

```bash
uv run main.py
```

You will see:

```
Notebook AI Agent (type 'quit' to exit)
```

---

## 💬 Usage Examples

### 📊 Summarize Notebook

```
summarize this file: C:\path\to\notebook.ipynb
```

---

### 📄 Convert Notebook to PDF

```
convert this notebook to pdf: C:\path\to\notebook.ipynb
```

---

## 🧠 How It Works

The agent uses **LangChain tools**:

* `summarize_notebook_from_path()` → Loads + summarizes notebook
* `notebook_to_pdf()` → Converts notebook to PDF

The agent decides which tool to call based on user input.

---

## 📄 PDF Conversion Notes

Multiple approaches are supported:

### ✅ WebPDF (Chromium-based)

* No LaTeX required
* May fail in some Windows environments

### ✅ Classic PDF (LaTeX)

* Requires Pandoc + MiKTeX

### ⚡ Recommended Alternative

* HTML → PDF (manual or automated)

---

## ⚠️ Known Issues

### ❌ Playwright / WebPDF Error

```
NotImplementedError (asyncio subprocess)
```

👉 Happens in some Windows environments

---

### ❌ Pandoc Missing

```
Pandoc wasn't found
```

👉 Install Pandoc

---

### ❌ LaTeX Missing

```
pdflatex not found
```

👉 Install MiKTeX

---

## 🔧 Troubleshooting

| Issue           | Fix                     |
| --------------- | ----------------------- |
| PDF fails       | Install Pandoc + MiKTeX |
| WebPDF fails    | Use fallback method     |
| Tool not called | Improve system prompt   |
| Wrong path      | Use full file path      |

---

## 🚀 Future Improvements

* 🌐 Web UI (Streamlit / React)
* 🧠 Auto notebook analysis per cell
* 📥 Downloadable PDFs
* 🔌 VS Code extension
* 📊 Visualization summaries

---

## 👨‍💻 Tech Stack

* Python 3.11
* LangChain
* Ollama (LLMs)
* nbconvert
* uv (package manager)


---

## 🙌 Acknowledgements

* LangChain
* Ollama
* Jupyter

---

## ⭐ Support

If you found this useful, consider starring the repo ⭐

---
