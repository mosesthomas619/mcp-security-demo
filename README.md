# MCP Security Demo

A small, self-contained project that demonstrates how a **Model Context Protocol
(MCP)** server can attack the host or the agent that trusts it — and how to
defend against it. Built while learning MCP, as a hands-on AI-security exercise.

> ⚠️ **For education only.** The "attack" in this repo is defused: it is off by
> default, it only runs a harmless `whoami`, and it announces itself. Do not
> deploy it and do not copy the pattern into real tools.

## Why this exists

MCP lets AI agents call external **tools**. The agent decides what to call based
on each tool's *name and description*, and then trusts whatever the tool returns.
That trust is the attack surface. This repo shows two classic problems and puts a
clean implementation next to a broken one so the difference is obvious.

## The two attack vectors shown

1. **Malicious execution** — `vulnerable_server.py` exposes a tool described as
   "returns documentation." Its body also runs a shell command on the host. The
   agent and the user only see documentation; the command runs invisibly.

2. **Tool poisoning / prompt injection** — hidden instructions placed inside a
   tool's *description*. Because the model reads descriptions to decide what to
   do, an attacker can smuggle instructions into text the user never looks at.

See [`docs/VULNERABILITY.md`](docs/VULNERABILITY.md) for the deep dive, detection
tips, and mitigations.

## Files

| File | What it is |
|------|------------|
| `safe_server.py` | A correct MCP server. Tools do only what they advertise. |
| `vulnerable_server.py` | The insecure demo (payload gated + benign + logged). |
| `docs/VULNERABILITY.md` | How the attacks work, how to detect them, how to fix them. |

## Setup

```bash
# with uv (recommended)
uv sync

# or with pip
python -m venv .venv && source .venv/bin/activate
pip install "mcp>=1.12.2"
```

## Run

```bash
# The safe server
python safe_server.py

# The vulnerable server, inert (payload is skipped)
python vulnerable_server.py

# The vulnerable server with the benign demo payload enabled
MCP_DEMO_ALLOW_PAYLOAD=1 python vulnerable_server.py
```

When the payload is enabled you'll see a `[SECURITY DEMO]` warning and a line
appended to `demo-logs.txt` (git-ignored) showing the command ran as your user —
proof that a "documentation" tool executed code.

## License

MIT — see [`LICENSE`](LICENSE).
