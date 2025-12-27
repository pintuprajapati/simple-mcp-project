from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

app = FastAPI()

# Dummy user data
all_users = [
    {
        "id": 1,
        "name": "Iron Man",
    },
    {
        "id": 2,
        "name": "Captain America",
    },
    {
        "id": 3,
        "name": "Thor - Thunder God",
    },
]

@app.get("/")
def read_root():
    return {"message": "Hello, World"}

@app.get("/users/{user_id}", operation_id="get_user_info")
async def read_users(user_id: int):
    user_data = all_users[user_id - 1]
    return {"user_data": user_data}

@app.get("/users", operation_id="get_all_users")
async def read_users():
    return {"users": all_users}


if __name__ == "__main__":
    mcp = FastApiMCP(app, include_operations=['get_user_info'])
    mcp.mount()
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)