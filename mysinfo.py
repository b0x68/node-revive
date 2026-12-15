import subprocess

command = [
    "sinfo", "-N", "-h",
    "-t", "drain,down,fail,maint",
    "-p", "<partition>",
    "-o", "%N|%T|%P|%E|%H",
]

result = subprocess.run(command, capture_output=True, text=True, check=True)
lines = result.stdout.strip().splitlines()

for line in lines:
    parts = line.split("|")
    node = parts[0]
    status = parts[1]
    reason = parts[3]
    print(node + " is " + status + ": "  + reason)
