from langchain_community.llms import Ollama

# Initialize Ollama with your chosen model
llm = Ollama(model="llama3.1:8b")

# Invoke the model with a query
response = llm.invoke("What is LLM?")
print(response)


