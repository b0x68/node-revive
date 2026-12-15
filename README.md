# node-revive

Finds Slurm nodes that are drained, down, failed, or in maintenance, and shows why. Working toward automated health checks and BMC power-cycle recovery.

## Requirements

- Python 3.7+
- Run on a host with Slurm client tools (`sinfo`), such as a login node
- No third-party packages

## Usage

```
python3 node_revive.py
```

Example output:

```
node101 is drained: GPU fell off bus
node205 is down: Not responding
```

## Roadmap

- [x] List drained/down nodes with reasons
- [ ] Classify faults (GPU / Xid, unresponsive, other)
- [ ] SSH health checks (GPU count via nvidia-smi)
- [ ] BMC power-cycle via IPMI/Redfish
- [ ] Return healthy nodes to service
