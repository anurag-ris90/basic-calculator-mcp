from mcp.server.fastmcp import FastMCP
import time
import logging

mcp = FastMCP(name="basic_geometry_calculator")


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    filename="mcp_server.log",  # This line tells it to create and use a file
    filemode="a",  # Use 'a' to append to the file on each run, or 'w' to overwrite it
)

logger = logging.getLogger(__name__)


class MCPError(Exception):
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{self.code}] {self.message}")


@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two integers

    Args:
        a: first integer
        b: second integer

    Returns:
        The sum of a and b
    """
    res = a + b
    logger.info(f"Result of add function/tool: {res = }")
    return res


@mcp.tool()
def divide(a: int, b: int) -> float:
    """
    Divides two integers

    :param a: Numerator
    :param b: Denominator
    :return: Result of the division
    """
    if b == 0:
        raise MCPError(code=400, message="Division by zero is not allowed")
        # raise ToolError("Cannot divide by zero. Please provide a non-zero divisor.")
    res = a / b
    logger.info(f"Divide: {a} / {b} = {res}")

    return res


@mcp.tool()
def calculate_area(width: int, height: int) -> int:
    """Calculate the area of a rectangle. Use this to help with geometry."""
    return width * height


@mcp.tool()
def long_running_process(steps: int) -> str:
    """
    Docstring for long_running_process

    :param steps: No. of steps to elongate the processing
    """
    for i in range(steps):
        print(f"Processing step {i} of {steps}")
        time.sleep(0.5)

    return "Process complete!"


@mcp.resource("config://status")
def get_status() -> str:
    """Get the current system status."""
    return "System is online and running on FastMCP!"


@mcp.resource("users://{user_id}/profile")
def get_user(user_id: str) -> str:
    return f"This is the profile for user {user_id}"


# 4. Define a Prompt (Templates for the AI to follow)
@mcp.prompt()
def explain_geometry(shape: str) -> str:
    """A prompt to help the user understand a specific shape."""
    return f"Please explain the geometric properties of a {shape} in simple terms."


if __name__ == "__main__":
    mcp.run(transport="stdio")



'''
pip install cmcp

cmcp 'python3 main.py' tools/call name=add arguments:='{"a": 2, "b": 3}'

cmcp 'python3 main.py' tools/call name=divide arguments:='{"a": 6, "b": 2}'

cmcp 'python3 main.py' tools/call name=long_process arguments:='{"steps": 2}'
'''