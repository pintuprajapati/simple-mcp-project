from fastmcp import FastMCP
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware import Middleware
from notes import notes_collection

mcp = FastMCP(name="Notes App")

middleware = Middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@mcp.tool()
async def get_notes(user_id: int):
    """ Get all notes for a user """

    notes = notes_collection[user_id - 1]
    if not notes:
        return "no notes foun"
    
    return notes

@mcp.tool()
async def add_notes(user_id: int, title: str, content: str):
    """ Get all notes for a user """

    notes = notes_collection[user_id - 1]
    if not notes:
        return "no notes foun"
    
    notes['title'] = title
    notes['content'] = content

    return notes

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
        middleware=[middleware]
    )
