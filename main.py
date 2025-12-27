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
async def get_notes(id: int):
    """ Get a note by id """
    
    for note in notes_collection:
        if note['id'] == id:
            print('Note:', note)
            return note
    
    return "Note not found"

@mcp.tool()
async def add_notes(id: int, title: str, content: str):
    """ Add a note """

    if not id:
        return "ID is required to add a note"

    new_note = {
        'id': id,
        'title': title,
        'content': content
    }
    notes_collection.append(new_note)

    # verify where the note was added
    for note in notes_collection:
        if note['id'] == id:
            # Since it's a mock data from a file, we just return the added notes (not adding to the file itself - usually we add in DB)
            print("New Note:", note)
            return "Note added successfully"
    
    return "Note not added successfully"

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
        middleware=[middleware]
    )
