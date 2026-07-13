from langchain.tools import tool
from langchain_mistralai import ChatMistralAI

@tool
def multiply(a:int,b:int)->int:
    """Multiply two numbers"""
    return a*b

llm = ChatMistralAI(
    model="mistral-small-2506"
)

llm_with_tool = llm.bind_tools(
    [multiply]
)

response = llm_with_tool.invoke(
    "Use multiply tool for 10 and 20"
)

tool_call = response.tool_calls[0]

result = multiply.invoke(
    tool_call["args"]
)

print(result)