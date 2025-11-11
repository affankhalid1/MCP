from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from pydantic import BaseModel, Field

mcp = FastMCP(name="FastMCP", stateless_http=True)

docs = {
    "intro":  "This is a simple example of a stateless MCP server.",
    "readme": "This server supports basic MCP operations.",
    "guide": "Refer to the documentation for more details."
}

@mcp.resource("docs://documents",mime_type="application/json")
def list_docs():
    """List all available documents."""
    return list(docs.keys())

print("list_docs() ", list_docs())

@mcp.resource("docs://documents/{doc_name}",mime_type="application/json")
def read_doc(doc_name:str):
    """Read a specific document"""
    if doc_name in docs:
        return {"name":doc_name, "content": docs[doc_name]}
    else:
        return f"Document ({doc_name}) not found"

@mcp.prompt(
    name = "format",
    description="Rewrites the contents of document in Markdown format."
)
def format_document(
    doc_id: str = Field(description="Id of the document to format")
) -> list[base.UserMessage]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax.

    The id of the document you need to reformat is:
    <document_id>
    {doc_id}
    </document_id>

    Add in the headers, bullet points, tables, etc as necessary.
    """
    return [base.UserMessage(content=prompt), base.AssistantMessage(content="its nice to meet you!")]
    

mcp_server = mcp.streamable_http_app() 