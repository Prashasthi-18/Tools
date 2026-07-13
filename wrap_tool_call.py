from dotenv import load_dotenv
load_dotenv()

import os
import requests

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_mistralai import ChatMistralAI
from langchain_community.tools.tavily_search import TavilySearchResults
from rich import print
from langchain.agents.middleware import wrap_tool_call