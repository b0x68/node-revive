import subprocess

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
    reason = parts[3]
    nodes[node] = {"status": Status, "Reason": reason}

    for node, state in nodes.items():
        print(f"{node}: {state['status']} - {state['Reason']}")
