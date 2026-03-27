from langchain_core.messages import HumanMessage
from agent import create_notebook_agent


def main():
    agent = create_notebook_agent()

    print("Notebook AI Agent (type 'quit' to exit)\n")
    print("Prompt examples:\n - 'Summarize the notebook at C:/path/to/notebook.ipynb (full path)'\n - 'Convert this notebook at C:/path/to/notebook.ipynb to PDF (full path)'\n")

    while True:
        query = input("You: ").strip()

        if query.lower() in ("quit", "exit"):
            break

        response = agent.invoke({
            "messages": [HumanMessage(content=query)]
        })

        print("AI:", response["messages"][-1].content)


if __name__ == "__main__":
    main()