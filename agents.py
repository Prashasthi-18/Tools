from dotenv import load_dotenv
load_dotenv()

import os
import requests

from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_mistralai import ChatMistralAI
from rich import print
from langchain_core.messages import HumanMessage, ToolMessage


# ==================================
# WEATHER TOOL
# ==================================
@tool
def get_weather(city: str) -> str:
    """Get current weather of a city"""

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
        #https://api.openweathermap.org/data/2.5/weather - Base URL
        #?q=Hyderabad - Give weather of Hyderabad
        #&appid=abcd1234 - Used for authentication. OpenWeather checks:Is this user allowed to access the API?
        #&units=metric : Metric system.Temperature will be returned in: Celsius instead of Kelvin.
    )

    response = requests.get(url)    #This sends an HTTP GET request.
                                    #Think of it as: Python → OpenWeather Server
                                    #Request: Give me Hyderabad weather. Server responds.
                                    #<Response [200]> --> Success
    data = response.json()

    if str(data.get("cod")) != "200":   #"404" != "200"
        return f"Error: {data.get('message')}"

    temp = data["main"]["temp"]
    #{"main": { "temp": 31.5 } }
    desc = data["weather"][0]["description"]
    #"weather": [ first item [0] { "description": "clear sky" }]

    return f"Weather in {city}: {desc}, {temp}°C"


# ==================================
# SEARCH TOOL
# ==================================
@tool
def search_web(query: str) -> str:
    """Search the web using Tavily"""

    search_tool = TavilySearchResults(max_results=3)

    results = search_tool.invoke(query)

    output = ""

    for result in results:
        title = result["title"]
        url = result["url"]
        content = result["content"]

        output += f"- {title}\n"
        output += f"🔗 {url}\n"
        output += f"📝 {content}\n\n"

    return output


# ==================================
# LLM
# ==================================
llm = ChatMistralAI(
    model="mistral-small-2506"
)


# ==================================
# TOOL BINDING
# ==================================
tools = [get_weather, search_web]

llm_with_tool = llm.bind_tools(tools)


tool_map = {
    "get_weather": get_weather,
    "search_web": search_web
}


# ==================================
# CHAT LOOP
# ==================================
messages = []

print("City Intelligence System")
print("Type 'exit' to quit\n")

while True:

    user_input = input("You : ")

    if user_input.lower() == "exit":
        break

    messages.append(
        HumanMessage(content=user_input)
    )

    while True:

        result = llm_with_tool.invoke(messages)

        messages.append(result)

        # TOOL REQUIRED
        if result.tool_calls:

            for tool_call in result.tool_calls:

                tool_name = tool_call["name"]

                print(
                    f"\nAgent wants to call: {tool_name}"
                )

                # HUMAN IN THE LOOP
                confirm = input(
                    "Approve? (yes/no): "
                )

                if confirm.lower() == "no":

                    print(
                        "Tool call denied."
                    )

                    break

                tool_result = tool_map[
                    tool_name
                ].invoke(tool_call["args"])

                print(
                    "\nTool Result:"
                )
                print(tool_result)

                messages.append(
                    ToolMessage(
                        content=tool_result,
                        tool_call_id=tool_call["id"]
                    )
                )

            continue

        else:

            print(
                "\nAssistant:",
                result.content
            )

            break