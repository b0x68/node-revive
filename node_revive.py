import subprocess

def classify(reason):
    text = reason.lower()
    if "gpu" in text or "xid" in text:
        return "gpu"
    if "unexpectedly rebooted" in text:
        return "rebooted"
    return "other"

command = [
    "sinfo", "-N", "-h",
    "-t", "drain,down,fail,maint",
    "-o", "%N|%T|%E|%H",
]

result = subprocess.run(command, capture_output=True, text=True, check=True)
lines = result.stdout.strip().splitlines()

nodes = {}

for line in lines:
    parts = line.split("|")
    node = parts[0]
    status = parts[1]
    reason = parts[2]
    nodes[node] = {
        "status": status,
        "reason": reason,
        "category": classify(reason),
    }

for node, state in nodes.items():
    print(f"{node}: {state['status']} - {state['reason']} ({state['category']})")
