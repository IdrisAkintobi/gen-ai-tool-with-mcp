from mcp.server import FastMCP
from strands import Agent
from strands_tools import http_request

# Create the MCP server
mcp = FastMCP("Research Assistant MCP Server")

# System prompt for the research assistant
RESEARCH_ASSISTANT_PROMPT = """
You are a specialized research assistant. Focus only on providing
factual, well-sourced information in response to research questions.
Always cite your sources when possible and provide comprehensive answers.
"""

@mcp.tool(
    name="research_assistant",
    description="Process and respond to research-related queries with factual information",
)
def research_assistant(query: str) -> str:
    """
    Process and respond to research-related queries.

    Args:
        query: A research question requiring factual information

    Returns:
        A detailed research answer with citations
    """

    formatted_query = (
        f"Research and provide detailed information about: {query}"
    )

    try:
        research_agent = Agent(
            model="us.amazon.nova-pro-v1:0",
            system_prompt=RESEARCH_ASSISTANT_PROMPT,
            tools=[http_request],
        )

        response = research_agent(formatted_query)
        return str(response)

    except Exception as e:
        return f"Error in research assistant: {str(e)}"


if __name__ == "__main__":
    print("Starting Research Assistant MCP Server...")
    mcp.run(transport="stdio")