# import requests


# URL = "http://localhost:8000/mcp"

# PAYLOAD = {
#     "jsonrpc":"2.0",
#     "method":"tools/list",
#     "params":{},
#     "id":1
# }


# HEADERS = {
#     "Content-Type":"application/json",
#     "Accept":"application/json, text/event-stream"
# }

# response = requests.post(URL, json=PAYLOAD, headers=HEADERS, stream=True)

# for line in response.iter_lines():
#     if line:
#         print(line.decode('utf-8'))

import asyncio
from mcp import ClientSession, types
from mcp.client.streamable_http import streamablehttp_client
from contextlib import AsyncExitStack
from typing import Any
from pydantic import AnyUrl
import json


class MCPClient:
    def __init__(self, url):
        self.url = url
        self.stack = AsyncExitStack()
        self._sess = None
    
    async def __aenter__(self):
        read, write, _ = await self.stack.enter_async_context(
            streamablehttp_client(self.url)
        )
        self._sess = await self.stack.enter_async_context(
            ClientSession(read, write)
        )
        await self._sess.initialize()
        return self
    
    async def __aexit__(self, *args):
        await self.stack.aclose()

    async def list_tools(self) -> list[types.Tool]:
        result: types.ListToolsResult = await self._sess.list_tools()
        return result.tools
    
    async def list_resources(self) -> list[types.Resource]:
        result: types.ListResourcesResult = await self._sess.list_resources()
        return result.resources
    
    async def list_resource_templates(self) -> list[types.ResourceTemplate]:
        assert self._sess, "Session not available"
        result : types.ListResourceTemplatesResult = await self._sess.list_resource_templates()
        return result.resourceTemplates
    
    async def read_resource(self, uri:AnyUrl) -> types.TextResourceContents | types.BlobResourceContents:
        assert self._sess, "Session is not available"
        result : types.ReadResourceResult = await self._sess.read_resource(uri)
        # print("READ RESOURCES DICT", result.__dict__)
        resource = result.contents[0]
        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                try:
                    return json.loads(resource.text)
                except  json.JSONDecodeError as e:
                    print(f"Error decoding JSON: {e}")
        return resource.text
    
    async def read_resource_template():
        pass



async def main():
    async with MCPClient("http://localhost:8000/mcp") as client:
        # tools = await client.list_tools()
        # print(tools, "tools")
        # # for tool in tools:
        # #     print(tool)
        # resources = await client.list_resources()
        # print(resources, " resources")
        # read_resources = await client.read_resource("docs://documents")
        # print("READ RESOURCES", read_resources)

        # template = await client.list_resource_templates()
        # print("LIST RESOURCE TEMPLATES", template)
        
        read_resources = await client.read_resource("docs://documents/habibi")
        print("READ RESOURCES", read_resources)

asyncio.run(main())