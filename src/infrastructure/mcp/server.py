import click
from fastmcp import FastMCP

#from kubrick_mcp.prompts import general_system_prompt, routing_system_prompt, tool_use_system_prompt
#from kubrick_mcp.resources import list_tables
from src.tools.math_operations import (
    add,
    subtract,
    multiply,
    divide,
)


def add_mcp_tools(mcp: FastMCP):
    mcp.add_tool(
        name="add",
        description="Add two numbers together.",
        fn=add,
        tags={"math", "arithmetic"},
    )

    mcp.add_tool(
        name="subtract",
        description="Subtract one number from another.",
        fn=subtract,
        tags={"math", "arithmetic"},
    )

    mcp.add_tool(
        name="multiply",
        description="Multiply two numbers.",
        fn=multiply,
        tags={"math", "arithmetic"},
    )

    mcp.add_tool(
        name="divide",
        description="Divide one number by another.",
        fn=divide,
        tags={"math", "arithmetic"},
    )


# def add_mcp_resources(mcp: FastMCP):
#     mcp.add_resource_fn(
#         fn=list_tables,
#         uri="file:///app/.records/records.json",
#         name="list_tables",
#         description="List all video indexes currently available.",
#         tags={"resource", "all"},
#     )


# def add_mcp_prompts(mcp: FastMCP):
#     mcp.add_prompt(
#         fn=routing_system_prompt,
#         name="routing_system_prompt",
#         description="Latest version of the routing prompt from Opik.",
#         tags={"prompt", "routing"},
#     )

#     mcp.add_prompt(
#         fn=tool_use_system_prompt,
#         name="tool_use_system_prompt",
#         description="Latest version of the tool use prompt from Opik.",
#         tags={"prompt", "tool_use"},
#     )

#     mcp.add_prompt(
#         fn=general_system_prompt,
#         name="general_system_prompt",
#         description="Latest version of the general prompt from Opik.",
#         tags={"prompt", "general"},
#     )


mcp = FastMCP("VideoProcessor")

#add_mcp_prompts(mcp)
add_mcp_tools(mcp)
#add_mcp_resources(mcp)


@click.command()
@click.option("--port", default=9090, help="FastMCP server port")
@click.option("--host", default="0.0.0.0", help="FastMCP server host")
@click.option("--transport", default="streamable-http", help="MCP Transport protocol type")
def run_mcp(port, host, transport):
    """
    Run the FastMCP server with the specified port, host, and transport protocol.
    """
    mcp.run(host=host, port=port, transport=transport)


if __name__ == "__main__":
    run_mcp()
