import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, function_tool

# Load the environment variables from the .env file
load_dotenv()
set_tracing_disabled(disabled=True)


gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

@function_tool
def add(n1:int,n2:int)->str:
    """add two numbers"""
    print("add tool fired ---->")
    return n1 + n2

prompt = input("Enter Your Question: ")

agent: Agent = Agent(
    name="Math Assistant",
    instructions="You are a math assistant: solve any math problem for non-addition queries.For additions always call the add tool to return the answer",
    tools=[add],
    model=model
)

result = Runner.run_sync(starting_agent=agent, input=prompt,)

print(result.final_output)