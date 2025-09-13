import os
from dotenv import load_dotenv
from openai import OpenAI
from openai.agents import Agent
from openai.agents.plugins import McpServerPlugin

# Load environment variables from .env
load_dotenv()

# Initialize OpenAI client
client = OpenAI()

# Create an MCP client plugin pointing to the MCP server
mcp_plugin = McpServerPlugin(
    name="math_mcp_server",
    type="mcp",
    transport="streamable-http",
    url="http://localhost:9090"  # URL of the MCP server defined in server.py
)

# Create the math agent using GPT-4.1 and attach the MCP plugin
math_agent = Agent(
    client=client,
    model="gpt-4.1",
    plugins=[mcp_plugin],
)
