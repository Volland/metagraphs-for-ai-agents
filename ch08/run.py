import hook
h = hook.MemoryHook()
task = {"id": "task-7f3a", "contextId": "ctx-report-42",
        "status": {"state": "TASK_STATE_WORKING"}}
print(h.on_task("planner", "searcher", task))
req = {"jsonrpc": "2.0", "id": 12, "method": "tools/call",
       "params": {"name": "search_papers", "arguments": {"query": "graph memory agents"}}}
res = {"jsonrpc": "2.0", "id": 12,
       "result": {"resultType": "complete", "isError": False,
                  "content": [{"type": "text", "text": "24 papers found ..."}]}}
print(h.on_tool_call("searcher", "scholar", "task-7f3a", req, res))
task["status"]["state"] = "TASK_STATE_COMPLETED"
print(h.on_task("planner", "searcher", task))
