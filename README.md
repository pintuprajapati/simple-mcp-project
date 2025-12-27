# Simple MCP Project

Simple example demonstrating an MCP-enabled FastAPI service with a couple of user endpoints.

**Prerequisites:**
- Python 3.8+
- Install dependencies listed below (FastAPI, uvicorn, fastapi-mcp)

**Install**

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install requirements.txt
```

**Run the service**

```bash
python main.py
```

This starts the app on `http://0.0.0.0:8000`.

**Available endpoints**
- `GET /` — simple health/message endpoint
- `GET /users/{user_id}` — get a single user by id (operation id: `get_user_info`)
- `GET /users` — list all users (operation id: `get_all_users`)

Examples:

Request user with id 2:

```bash
curl http://localhost:8000/users/2
```

List all users:

```bash
curl http://localhost:8000/users
```

**Notes**
- The project mounts MCP operations (see `main.py`) so tools that integrate with MCP can call `get_user_info`.

**Reference**
- Getting started / installation: https://gofastmcp.com/getting-started/installation

---
**Swagger docs**

- Swagger UI: http://localhost:8000/docs

**Setup MCP server config on VS Code**
1. Start the fastapi server: `python main.py`
2. Click here on vs-code co-pilot chat:
- ![alt text](images/image.png)
3. You can see the MCP icon no. 1 and there won't be any mcp server we created (yet) in no. 2:
- ![alt text](images/image-1.png)
4. Click on mcp icon (no. 1 as per above image) and select the 2nd HTTP option and provide a name for your mcp server:
- ![alt text](images/image-2.png)
- ![alt text](images/image-3.png)
5. You can any option you want (I'm choosing 3rd option as I'm using wsl):
- ![alt text](images/image-4.png)
6. You will see auto-generated mcp-config. You can change it if you want:
- 6.1 - you updat the server name if you want or keep it as it is
- 6.2 - Add the local mcp url: `http://localhost:8000/mcp`
- ![alt text](images/image-5.png)
7. Final mcp server configu would look like this:
    ```json
    {
        "servers": {
            "fastapi-mcp": {
                "url": "http://localhost:8000/mcp",
                "type": "http"
            }
        },
        "inputs": []
    }
    ```

8. Now, again click on icon which is show in step 2. This time you can see your configured MCP server. (something like this)
- ![alt text](images/image-6.png)
- Click on 'start' button
- ![alt text](images/image-7.png)

9.  If you see this icon in co-pilot chat then click on it and start the mcp server
- ![alt text](images/image-8.png)

9. Now as question in chat (select 'agent' and 'auto' - Don't keep 'ask/chat'):
- Type your query and press enter. It will automatically select the mcp server
    - if it dones't give answer using mcp server then try changing the model
- Click on allow
- ![alt text](images/image-9.png)
- ![alt text](images/image-10.png)
