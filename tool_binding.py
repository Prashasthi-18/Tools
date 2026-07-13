from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain.tools import tool

from rich import print

#creating a tool
@tool
def get_text_length(text : str) -> int:
    """Returns the number of character in a given text"""
    return len(text)

llm = ChatMistralAI(model = "mistral-small-2506")

#tool-binding
llm_with_tool = llm.bind_tools([get_text_length])


#Step 1: LLM decides tool
result1 = llm.invoke("Returns the number of character in a given text : 'hello how are you'")
result2 = llm_with_tool.invoke("Returns the number of character in a given text : 'hello how are you'")


print(result1)
print()
print()
print(result2.tool_calls)
print(result2.tool_calls[0])

