from fastmcp import FastMCP
import random
import json

mcp=FastMCP(name='test remote server')

@mcp.tool
def addition(a : float , b: float)-> float:
    return a+b

@mcp.resource("info://server")
def server_info()-> str:
    "get information about this server"
    info={
        "name":"simple calculator server",
        "version":"1.0.0",
        "description":"add two numbers",
        "tools":['add'],
        "author":"Anshu"
    }
    return json.dumps(info , indent=2)

if __name__=="__main__":
    mcp.run(
        transport='http',
        host='0.0.0.0',
        port=8000
        )
