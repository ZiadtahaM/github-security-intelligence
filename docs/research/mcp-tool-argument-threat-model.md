# Hunting injection in MCP servers with CodeQL's `ai` threat model

*Run 2026-12-01. A methodology note and an honest negative result.*

MCP servers expose tools to an LLM agent. Every argument of a tool, resource or prompt handler is
chosen by the model — which prompt injection can steer — or by anyone who can reach the server over
HTTP. So a tool argument that flows into `exec`, a path, a SQL string or a deserializer is the same
shape of bug as untrusted web input reaching those sinks.

CodeQL now models this. The JavaScript libraries ship `ext/mcp.model.json` (since CLI 2.27.5) and the
Python libraries ship `mcp.model.yml` / `fastmcp.model.yml` (github/codeql#22703), marking tool-handler
parameters as sources. **But they are sources of the opt-in `ai` threat model**, so a default scan does
not see them. You have to ask for it:

```
codeql database analyze db <suite> --threat-model=ai
```

## What I scanned

- **npm:** ~1,471 packages that are MCP servers (from the registry, by keyword and SDK dependency),
  filtered to the **158** that both register a tool and contain a dynamic `exec`/`spawn`/shell sink.
- **PyPI:** the **76** MCP packages in the top-15,000 most-downloaded list.
- Suites limited to the injection classes: command injection (incl. second-order / indirect),
  path injection, SSRF, code injection, SQL injection, unsafe deserialization, tar/zip slip —
  all with `--threat-model=ai`.

## What came back, and why none of it is a vulnerability

62 npm and several PyPI packages produced injection-class alerts whose source is a tool argument.
Reading the top leads by hand, every one falls into a category that is not a reportable bug:

| Category | Meaning | Examples (verified by reading the code) |
|---|---|---|
| **By-design command tool** | The tool's whole purpose is to run a command / SQL the caller supplies | `@agent-infra/mcp-server-commands`, `mcp-server-code-runner`, awslabs billing MCP `session_sql` (raw SQL over a local SQLite, by design) |
| **Operator-configured** | The "command" is an env var the server operator sets, not a tool argument | `mcp-3d-printer-server` (`BLENDER_MCP_COMMAND`) |
| **Correctly escaped** | A shell-quote sanitizer CodeQL doesn't model sits on the path | `mcp-ripgrep` (`escapeShellArg`, single-quote escaping); `@advanced-communities/salesforce-mcp-server` (`posixQuote`/`cmdQuote`, incl. Windows `sf.cmd` double-parse handling), identifiers via `validate_table_name`, data via `?` placeholders |
| **Local dev tooling / debug protocol** | Runs on the developer's own machine as its designed function | `react-native-ai-debugger`/`-devtools` Electron launcher; `@ohah/react-native-mcp-server` `eval` of its own debug-websocket message |
| **SSRF mislabel** | A `fetch(url)` the query counts under command injection | several `fetch(...)`-source rows |

So the honest result is **no clean reportable injection from MCP tool arguments** in this set — the same
outcome as two earlier, smaller hunts, now confirmed at scale and across both ecosystems.

## Why that is still worth writing down

1. **The `ai` threat model is off by default.** A maintainer who runs code scanning without
   `--threat-model=ai` will not see tool-argument flows at all. That is the single most useful takeaway
   for MCP authors: turn it on, or you are not scanning the attack surface that makes an MCP server an
   MCP server.
2. **The false-positive shapes are predictable.** Correct single-quote/`cmd.exe` escaping, `realpath` +
   containment on paths, `validate_*` allow-lists on SQL identifiers, and `?` placeholders are the
   sanitizers CodeQL's `ai` sources flow straight through. A reviewer who learns these four shapes can
   clear most of the noise fast.
3. **The real risk is "by design".** The most common pattern is a tool that deliberately runs a command
   or arbitrary SQL. That is not a CodeQL bug to report; it is a *design* question for whoever deploys
   the server (sandboxing, least privilege, not exposing it unauthenticated on a network). The
   defensive advice belongs in deployment guidance, not a CVE.

## How to reproduce

The prefilter (tool-registration regex + dynamic shell/exec sink) and the injection-only suites are
simple enough to re-run on a fresh crawl. The point of the prefilter is to spend CodeQL time only on
packages that both take tool input and reach a dangerous sink; on this set it cut 1,471 npm packages to
158. Scan extracted package tarballs (JS/TS only, no clone) with 2–4 parallel databases.

A finding that *would* be reportable has to clear all five columns above: a tool argument, with no
escaping or allow-list, reaching a sink that the server does not advertise as its purpose. I have not
found one yet; this note is so the next pass starts from the known dead ends instead of rediscovering
them.
