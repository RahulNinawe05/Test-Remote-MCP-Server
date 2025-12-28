from fastmcp import FastMCP
import random

mcp = FastMCP(name="Calculator MCP")

@mcp.tool
def add(a: float, b: float) -> float:
    """Addition of two Number"""
    return a + b

@mcp.tool
def subtract(a: float, b: float) -> float:
    """subtract of two Number"""
    return a - b

@mcp.tool
def multiply(a: float, b: float) -> float:
    """multiply of two Number"""
    return a * b

@mcp.tool
def divide(a: float, b: float):
    """divide of two Number"""
    if b == 0:
        return "Error: Division by zero"
    return a / b

@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Generate random number between min and max"""
    return random.randint(min_val, max_val)

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port= 3333)
