import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
import anthropic
import json

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
chroma_client = chromadb.PersistentClient(path="./chroma_db")
embedding_fn = embedding_functions.DefaultEmbeddingFunction()
collection = chroma_client.get_collection(
    name="taskflow_docs", embedding_function=embedding_fn
)

# Tool 1: search the documentation
def search_docs(query):
    results = collection.query(query_texts=[query], n_results=3)
    return "\n\n".join(results["documents"][0])

# Tool 2: a simple calculator, for numeric questions unrelated to docs
def calculate(expression):
    try:
        return str(eval(expression, {"__builtins__": {}}))
    except Exception as e:
        return f"Error: {e}"

tools = [
    {
        "name": "search_docs",
        "description": "Search the TaskFlow API documentation for relevant information",
        "input_schema": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"]
        }
    },
    {
        "name": "calculate",
        "description": "Evaluate a basic math expression, e.g. for rate limit math",
        "input_schema": {
            "type": "object",
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"]
        }
    }
]

def run_agent(user_question):
    messages = [{"role": "user", "content": user_question}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=500,
            tools=tools,
            messages=messages
        )

        if response.stop_reason != "tool_use":
            # Claude has a final answer, no more tools needed
            return response.content[0].text

        # Claude wants to use one or more tools — handle ALL of them
        messages.append({"role": "assistant", "content": response.content})

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"[Agent decided to use tool: {block.name}({block.input})]")

                if block.name == "search_docs":
                    result = search_docs(block.input["query"])
                elif block.name == "calculate":
                    result = calculate(block.input["expression"])
                else:
                    result = "Unknown tool"

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result
                })

        messages.append({"role": "user", "content": tool_results})
if __name__ == "__main__":
    print(run_agent("How many requests can I make in 8 hours on the free tier?"))