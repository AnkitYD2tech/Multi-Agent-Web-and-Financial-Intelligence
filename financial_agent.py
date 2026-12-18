import os
from phi.agent import Agent 
from phi.model.nvidia import Nvidia 
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()


os.environ["NVIDIA_API_KEY"] = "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"


web_search_agent = Agent(
    name="Web Search Agent",
    role="Search the Web for information",
    model=Nvidia(id="google/gemma-3n-e4b-it"), 
    tools=[DuckDuckGo()],
    instructions=["Always include Sources"],
    markdown=True,
)

## Financial Agent
finance_agent = Agent( 
    name="Finance AI Agent",
    model=Nvidia(id="google/gemma-3n-e4b-it"),
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, company_news=True)],
    instructions=["Use tables to display the data"],
    show_tool_calls=True,
    markdown=True,
)


multi_ai_agent = Agent(
    team=[web_search_agent, finance_agent],
    model=Nvidia(id="google/gemma-3n-e4b-it"),
    instructions=["Always include sources", "Use tables to display the data"],
    show_tool_calls=True,
    markdown=True,
)

multi_ai_agent.print_response("Summarize analyst recommendations and share the latest news for Tesla", stream=True)