import json, os, subprocess

TM, DB = os.environ.get("TM", "tm"), "events.db"
lit = json.dumps                         # a JSON string is a valid SPARQL literal

def tm(sparql):
    return subprocess.run([TM, "query", DB, "--sparql", sparql],
                          capture_output=True, text=True, check=True).stdout.strip()

class MemoryHook:
    """Orchestrator middleware: each A2A or MCP event becomes statements."""

    def on_task(self, sender, receiver, task):           # A2A task created or updated
        tid = lit(task["id"])
        state = "v:" + task["status"]["state"].removeprefix("TASK_STATE_").lower()
        if "true" not in tm(f"ASK {{ ?t v:a2aTaskId {tid} }}"):
            return tm(f"""INSERT DATA {{ v:{sender} v:delegatesTo v:{receiver} {{|
                v:a2aTaskId {tid} ; v:contextId {lit(task["contextId"])} ;
                v:state {state} |}} . }}""")
        return tm(f"""DELETE {{ ?t v:state ?old }} INSERT {{ ?t v:state {state} }}
                      WHERE {{ ?t v:a2aTaskId {tid} ; v:state ?old }}""")

    def on_tool_call(self, agent, server, task_id, req, res):   # MCP tools/call pair
        p, r = req["params"], res["result"]
        return tm(f"""INSERT {{ GRAPH ?t {{ v:{agent} v:calls v:{p["name"]} {{|
              v:mcpServer v:{server} ; v:arguments {lit(json.dumps(p["arguments"]))} ;
              v:resultType {lit(r["resultType"])} ; v:isError {str(r["isError"]).lower()} |}} }} }}
            WHERE {{ ?t v:a2aTaskId {lit(task_id)} }}""")
