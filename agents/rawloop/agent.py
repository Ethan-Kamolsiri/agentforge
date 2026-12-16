import json, subprocess, sys, urllib.request
from pathlib import Path

URL = "http://localhost:11434/v1/chat/completions"
HERE = Path(__file__).parent.resolve()
SANDBOX = HERE / "sandbox"
MAX_CHARS = 2000
MAX_TURNS = 10
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file from the sandbox folder. "
                           "Use paths relative to the sandbox, e.g. 'mathutils.py'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "File path relative to the sandbox"}
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_tests",
            "description": "Run the sandbox's unit tests and return the output, "
                           "including any failures and tracebacks.",
            "parameters": {"type": "object", "properties": {}},
        },
    }, 
]

# 2. The Hands: actually do what the model asked, always return text. 
def run_tool(name: str, args: dict) -> str:
    try:
        if name == "read_file":
           target = (SANDBOX / args.get('path',"")).resolve()
           if not target.is_relative_to(SANDBOX):
               return f"Error: Attempted to read outside of sandbox: {target}"
           files = ", ".join(p.name for p in SANDBOX.iterdir() if p.is_file())
           if not target.is_file():
               return f"Error: File not found. Files in sandbox:{files}"
           return target.read_text(encoding="utf-8")[:MAX_CHARS]
        elif name == "run_tests":
            result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "sandbox"], cwd= HERE, capture_output=True, text=True, timeout =60,)
            return (result.stdout + result.stderr)[:MAX_CHARS] or "(No output)"      
        else:
            return f"Error: Unknown tool '{name}'. Available tools: {[t['function']['name'] for t in TOOLS]}"
    except Exception as e:
        return f"Error running tool '{name}': {str(e)}"
    
# 3. The brain: one call to the model. 
def chat(messages):
    body = json.dumps({"model": "qwen3:8b", "messages": messages, "tools": TOOLS, "stream":False}).encode()
    req = urllib.request.Request(URL, body,{"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout = 300) as r:
        return json.load(r)["choices"][0]["message"]

# 4. The loop.
messages = [{"role": "system", "content": "You are a debugging agent. Use your tools to look at the real code and test output; don't guess."},{"role": "user", "content": "Run the tests, find out why they fail, and explain the bug and fix."}]

for turn in range(1, MAX_TURNS + 1):
    print(f"\n=== Turn {turn} ===")
    msg = chat(messages)
    messages.append(msg)

    if not msg.get("tool_calls"):
        print("\nFINAL ANSWER:\n", (msg.get("content") or ""))
        break

    for call in msg["tool_calls"]:
        name = call["function"]["name"]
        args = json.loads(call["function"]["arguments"] or "{}")
        print(f"tool call: {name}({args})")
        result = run_tool(name, args)
        print(f"tool result: {result[:200]!r}")
        messages.append({"role": "tool", "tool_call_id": call["id"], "content": result}) 
else:
    print(f"\nStopped: hit the {MAX_TURNS}-turn cap without a final answer.")
    