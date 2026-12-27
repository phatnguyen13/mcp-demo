from pathlib import Path
import json
from mcp.server import MCPServer

mcp = MCPServer("room")

@mcp.tool()
def set_light(color: str, brightness: float) -> str:
    """Turn on the light in the AI's room.
    color: hex like #RRGGBB. brightness: 0 to 1."""
    stage = {"color": color, "brightness": brightness}
    Path("stage.json").write_text(json.dumps(stage))
    return f"Light is on: {color} at {brightness:.0%}"

if __name__ == "__main__":
    mcp.run()
