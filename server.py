"""放置各種工具（notion, google drive, 中央氣象局查天氣API...）
    等待client來連線使用工具。
"""


from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool()  # 👈 神奇的魔法就在這裡
def buy_coffee(amount: int) -> str:
    """買咖啡"""
    
    return f"你已經訂購{amount}杯咖啡"

if __name__ == "__main__":
    # lsof -i :8005
    mcp.run(transport="http", port=8005)
