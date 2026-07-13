from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain.tools import tool
from rich import print

# creating a tool
@tool #Decorator - Converts a normal Python function into a LangChain Tool
def get_text_length(text: str) -> int:
    """Returns the number of character in a given text"""
    return len(text)

llm = ChatMistralAI(model="mistral-small-2506")

# tool-binding
llm_with_tool = llm.bind_tools([get_text_length])

# Step 1: LLM decides tool
result = llm_with_tool.invoke(
    "Use the get_text_length tool to find the length of : hello how are you"  #The model thinks: I have a tool available.  
                                                                #Should I use it? #Answer: YES, So it generates a tool call.
)

# Step 2-4: Execute the tool
if result.tool_calls:  #If the model requested any tool, run this code
    tool_call = result.tool_calls[0]  #tool_call becomes: {"name":"get_text_length","args":{"text":"hello how are you"}}
    tool_result = get_text_length.invoke(tool_call["args"]) #execute the tool - get_text_length(text="hello how are you")
    #tool_result = 17

    # Step 5: Send back to LLM
    final_result = llm.invoke(
        f"the length of text is {tool_result}"
    )

print(final_result.content)

print(get_text_length.invoke({'text': 'hello how are you'}))
print(get_text_length.invoke({'name': 'get_text_length', 'args': {'text': 'hello how are you'}, 'id': 'gJjyGOIUp', 'type': 'tool_call'}))



#get_text_length(text: str) -> int:
# Parameter
# text:str
# Means: text = string
# Example: get_text_length("hello") - Valid.

# Return Type
# -> int -  Means: returns an integer
# Example:5,9,4,17

# Docstring
# """Returns the number of character in a given text"""
# Most important part. The LLM reads this. It understands: This tool counts characters.

# bind_tools()
# Syntax: llm.bind_tools(
#           [tool1, tool2, tool3]
#         )

# Example:
# llm.bind_tools(
#     [
#         weather_tool,
#         search_tool,
#         calculator_tool
#     ]
# )

# The model now knows: Tool Name: get_text_length
# Description: Returns the number of character in a given text

# print(result.tool_calls)
# gives:
# [
#     {
#         'name':'get_text_length',
#         'args':{
#             'text':'hello how are you'
#         }
#     }
# ]