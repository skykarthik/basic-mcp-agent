# import os
# from dotenv import load_dotenv
# from openai import OpenAI
# from agents import Agent
# from agents import McpServerPlugin
# from agents.mcp import MCPServerStreamableHttp
# import asyncio

# # Load environment variables from .env
# load_dotenv()

# # Initialize OpenAI client
# client = OpenAI()

# async with MCPServerStreamableHttp(
#         name="Streamable HTTP Python Server",
#         params={
#             "url": "http://localhost:8000/mcp",
#             "headers": {"Authorization": f"Bearer {token}"},
#             "timeout": 10,
#         },
#         cache_tools_list=True,
#         max_retry_attempts=3,
#     ) as server:


# # Create an MCP client plugin pointing to the MCP server
# mcp_plugin = McpServerPlugin(
#     name="math_mcp_server",
#     type="mcp",
#     transport="streamable-http",
#     url="http://localhost:9090"  # URL of the MCP server defined in server.py
# )

# # Create the math agent using GPT-4.1 and attach the MCP plugin
# math_agent = Agent(
#     client=client,
#     model="gpt-4.1",
#     plugins=[mcp_plugin],
# )


import asyncio
import os

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp
from agents.model_settings import ModelSettings


async def main() -> None:
    #token = os.environ["MCP_SERVER_TOKEN"]
    async with MCPServerStreamableHttp(
        name="Streamable HTTP Python Server",
        params={
            "url": "http://localhost:9090/mcp",
            #"headers": {"Authorization": f"Bearer {token}"},
            "timeout": 10,
        },
        cache_tools_list=True,
        max_retry_attempts=3,
    ) as server:
        agent = Agent(
            name="Assistant",
            instructions="Use the MCP tools to answer the questions.",
            mcp_servers=[server],
            model_settings=ModelSettings(tool_choice="required"),
            model="gpt-4.1",
        )

        result_stream = Runner.run_streamed(agent, "12 / 6 × 3 / 2 = ")

        async for event in result_stream.stream_events():
            # Print relevant info for debugging and output
            if event.type == "tool_call":
                print(f"[TOOL CALL] {event.tool_call.name}({event.tool_call.arguments})")
            elif event.type == "tool_result":
                print(f"[TOOL RESULT] {event.output}")
            elif event.type == "final_output":
                print(f"[FINAL OUTPUT] {event.output}")

asyncio.run(main())
