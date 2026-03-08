from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List
from langchain.agents import create_agent
#2 things for agent: tools and llm
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
# from tavily import TavilyClient

load_dotenv()


# Using tavily api
# tavily = TavilyClient()
# @tool
# def search(query: str) -> str:
#     """"
#     Tool that searches over the internet for the given query and returns relevant information.
#     Args:
#         query: The search query.
#     Returns:
#         The search results.
#     """
#     return tavily.search(query=query)

class Source(BaseModel):
    """Schema for a source of information"""
    title: str = Field(description="The title of the source")
    url: str = Field(description="The link to the source")

class AgentResponse(BaseModel):
    """Schema for agent's response with the answer and the sources"""
    answer: str = Field(description="The answer to the user's query")
    sources: list[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)
tools = [TavilySearch()]
agent = create_agent(model=model, tools=tools, response_format=AgentResponse)


def main():
    user_input = "Give me 3 AI Intern job positions in Banglore, India (no linkedin pls) and also give me the links"
    response = agent.invoke({"messages":HumanMessage(content=user_input)})
    print(response["messages"][-1].content)

if __name__ == "__main__":
    main()
