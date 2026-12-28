from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch



llm = ChatOpenAI(model="openai/gpt-5", base_url="https://openrouter.ai/api/v1")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="Search for 3 Job postings for AI enigneer who has Langchain experience in linkedin in UAEuv a")})
    print(result["messages"][-1].content)
if __name__ == "__main__":
    main()
