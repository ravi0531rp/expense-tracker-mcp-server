Commands 

* Initialize
```sh
uv init
source activate .venv/bin/activate
uv add fastmcp
```

* How to run!
```sh
uv run main.py

fastmcp run main.py:mcp --transport http --port 8000

# or
fastmcp run main.py:mcp

# or
fastmcp dev apps main.py:mcp --mcp-port 9000 --dev-port 9090 --no-reload

```

* Inspector
```sh
uv run fastmcp dev inspector main.py
```

* How to use with Claude Desktop?
```sh
uv run fastmcp install claude-desktop main.py 

# and for the real app
uv run fastmcp install claude-desktop app.py 

```


* Deploy Remote

```sh
uvx prefect-cloud login

uvx prefect-cloud github setup

uvx prefect-cloud deploy <path/to/script.py:entrypoint_function_name> \
    --from <github-account>/<repo-name> \
    --name <deployment_name>
```