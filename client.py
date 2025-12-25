"""負責連接各種工具"""
import asyncio
from fastmcp import Client


client = Client("http://localhost:8005/mcp")

async def test_coffee_tool():
    async with client: 
        result = await client.call_tool(
            "buy_coffee", {"amount": 3}
        )

        print("\n--- 成功收到 server 回傳的結果 ---")
        print(result.content[0].text)


if __name__ == "__main__":
    
    asyncio.run(test_coffee_tool())
