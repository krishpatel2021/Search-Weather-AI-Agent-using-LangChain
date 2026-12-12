import os
import certifi
# import requests
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults

# to get pre defined prompt
from langchain_classic import hub

#reasoning and action
from langchain_classic.agents import create_react_agent, AgentExecutor

# make our own tool
from langchain.tools import tool
import requests

# ============================================
# LOAD ENV VARIABLES
# ============================================

os.environ["SSL_CERT_FILE"] = certifi.where()

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")

#max_result -> latest news then how many max news it give
search_tool = TavilySearchResults(max_results=2)

@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather information for a city.
    """
    url = (
        f"https://api.weatherstack.com/current?"
        f"access_key={WEATHERSTACK_API_KEY}&query={city}"
    )

    response = requests.get(url)

    data = response.json()

    if "current" not in data:
        return f"Could not fetch weather data for {city}"
    
    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )

result = search_tool.invoke("what is capital of america?")
print(result)
print(20)

# ============================================
# LLM
# ============================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

response1 = llm.invoke("giv eme joke about ai")
response1.content

# ============================================
# PROMPT
# ============================================
from langsmith import Client
# Initialize LangSmith client
client = Client()


# Pull the public ReAct prompt
prompt = client.pull_prompt(
    "hwchase17/react",
    dangerously_pull_public_prompt=True
)
print(prompt)

# ============================================
# TOOLS
# ============================================
tools = [search_tool, get_weather_data] #tool is null then finding tool not get go into infinte loop

# ============================================
# CREAT AGENT
# ============================================

agent = create_react_agent(
    llm = llm,
    tools = tools,
    prompt = prompt
)

# ============================================
# EXECUTOR
# ============================================

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,#output see in terminal
    handle_parsing_errors=(
        "Your response did not follow the required ReAct format. "
        "Use Thought, Action, Action Input, Observation, "
        "and Final Answer. If no tool is needed, provide "
        "Final Answer directly."
    ),
    max_iterations=2,
    max_execution_time=60
)

# ============================================
# RUN
# ============================================

response1 = agent_executor.invoke(
    {
        "input" : (
            "Find the capital of india"
            "and then find current weather of that capital city"
        )
    }
)
print(response1["output"])