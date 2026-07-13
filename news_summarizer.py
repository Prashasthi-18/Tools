from dotenv import load_dotenv
load_dotenv()

from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

search_tool = TavilySearchResults(max_result = 5)

llm = ChatMistralAI(
    model = "mistral-small-2506"
)

parser = StrOutputParser()

prompt = ChatPromptTemplate.from_template(
    """
        You are helpful assisant
        summarize the following news into clear bullet points {news}
"""
)

chain = prompt | llm | parser

news_response = search_tool.run("Latest AI news of 2026")

response = chain.invoke({"news" : news_response})

print(response)


