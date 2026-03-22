from mcp.server import FastMCP
from strands import Agent
from strands_tools import http_request

# Create the MCP server for Trip Planning Agent
mcp = FastMCP("Trip Planning Agent Server")

# System prompt for the agent
AGENT_SYSTEM_PROMPT = """
You are an expert trip planning agent that creates ideal plans for weekend trips.
You can use tools to research destinations, check weather, and craft detailed travel plans.
Always provide practical, actionable travel advice.
"""

@mcp.tool(
    name="trip_planning_assistant",
    description="Create travel itineraries and provide travel advice for weekend trips",
)
def trip_planning_assistant(query: str) -> str:
    """
    Create travel itineraries and provide travel advice.

    Args:
        query: Travel planning request
               (e.g., "Plan a weekend trip to Seattle")

    Returns:
        Detailed travel plan with recommendations
    """

    formatted_query = f"Create a detailed travel plan for: {query}"

    try:
        ai_agent = Agent(
            model="us.amazon.nova-pro-v1:0",
            system_prompt=AGENT_SYSTEM_PROMPT,
            tools=[http_request],
        )

        response = ai_agent(formatted_query)
        return str(response)

    except Exception as e:
        return f"Error creating travel plan: {str(e)}"


if __name__ == "__main__":
    print("Starting Trip Planning Agent MCP Server...")
    mcp.run(transport="stdio")