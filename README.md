# Corollary MCP server

Give your AI assistant a catalogue of open scientific AI: which model or tool fits a biology or chemistry task, what its licence allows, and where it runs online.

```
https://corollary-labs.com/mcp
```

A remote [Model Context Protocol](https://modelcontextprotocol.io) server from [Corollary](https://corollary-labs.com/?utm_source=github&utm_medium=corollary-mcp), an AI research agent for scientific discovery. Streamable HTTP, **no key, no account, nothing to install**, and read-only: everything it returns is already public on the site. It is listed in the official MCP Registry as `com.corollary-labs/corollary`.

It covers 400+ open scientific AI models (structure prediction, protein design, docking, antibodies, genomics, single-cell, chemistry and ADMET, simulation, pathology, weather), bioinformatics programs, public scientific databases, nf-core pipelines and datasets.

## Connect

**Claude Code**

```bash
claude mcp add --transport http corollary https://corollary-labs.com/mcp
```

**Claude (web and desktop)**: Settings → Connectors → Add custom connector

```
Name: Corollary
URL:  https://corollary-labs.com/mcp
```

**Cursor**: `~/.cursor/mcp.json`, or `.cursor/mcp.json` in a project

```json
{
  "mcpServers": {
    "corollary": { "url": "https://corollary-labs.com/mcp" }
  }
}
```

**VS Code**: `.vscode/mcp.json`

```json
{
  "servers": {
    "corollary": { "type": "http", "url": "https://corollary-labs.com/mcp" }
  }
}
```

**ChatGPT**: turn on developer mode in the connector settings, then create a connector with MCP server URL `https://corollary-labs.com/mcp` and authentication `none`.

**A client that only starts local servers**: bridge to the remote one with [`mcp-remote`](https://www.npmjs.com/package/mcp-remote)

```json
{
  "mcpServers": {
    "corollary": { "command": "npx", "args": ["-y", "mcp-remote", "https://corollary-labs.com/mcp"] }
  }
}
```

## Then ask

The way you would ask a colleague:

- *Which models can I use to design a protein binder, and which allow commercial use?*
- *Where can I run ESMFold without a GPU?*
- *Compare the antibody structure predictors.*
- *What does BUSCO measure, and how do I run it without installing it?*
- *How do I annotate a phage genome, start to finish?*
- *Is there an open model for ADMET prediction I can use in a company?*

## Tools

| Tool | What it does |
|---|---|
| `search_scientific_ai` | Search models, programs, databases, pipelines and datasets by name or task. Each result says what it does, its licence, and whether it runs online. |
| `get_scientific_ai_details` | The full reference for one entry: what it is, how it works, uses, strengths, limitations, citation, licence, and how to run it. Takes a name, an id or a page URL. |
| `compare_scientific_ai_for_task` | Every model or tool listed for a task such as protein design or molecular docking, with guidance on choosing between them. |
| `how_to_run_science_task` | For a piece of work (annotate a phage genome, dock a ligand, call variants, fit an IC50): the stages in order, the programs and databases used, and what commonly goes wrong. |
| `list_science_tasks` | Every analysis with a page and a written method. |
| `list_scientific_ai_tasks` | The task categories models and tools are compared in. |

All six are read-only and take a line of plain text or nothing. Results come back as Markdown for the model to read and as structured content for code.

## What an answer looks like

`search_scientific_ai` with `{"query": "design a protein binder", "kind": "model", "limit": 4}`, on 3 December 2026:

```
4 results for "design a protein binder":

**RFDiffusion** (model) — Generates de novo protein backbones and targeted binders using SE(3) denoising diffusion.
  https://corollary-labs.com/models/rfdiffusion
  Licence: Non-commercial (BSD-derived) — academic and non-commercial use only · On Corollary: runs online on a managed endpoint

**RFD4-Proteína** (model) — Designs a protein's sequence and all-atom structure together, conditioned on a target, motif, ligand or length.
  https://corollary-labs.com/models/rfd4-proteina
  Licence: BSD-3-Clause — commercial use permitted · On Corollary: runs online on a GPU started for the job

**BindCraft** (model) — An automated pipeline designing target-specific protein binders via AlphaFold2 co-folding hallucination and MPNN.
  https://corollary-labs.com/models/bindcraft
  Licence: MIT (code); PyRosetta and the AF2 parameters under their own terms — check the licence before commercial use · On Corollary: listed, not runnable here yet

**Promera** (model) — Generative model for biomolecular co-folding, binder filtering, and miniprotein and nanobody design.
  https://corollary-labs.com/models/bjing-mit/promera
  On Corollary: listed, not runnable here yet
```

## Finding versus running

This server finds and explains. It runs nothing, which is why it needs no key and no credits. Every result links to the page that runs the model, and there are three ways to run work:

- **In the browser**: open the model's page and press Run, or ask the [research agent](https://corollary-labs.com/agent) and it chooses and runs the models, tools and databases for you.
- **From code**: the [developer API](https://corollary-labs.com/developers), with the Python client and command line in [corollary-python](https://github.com/Corollary-Labs-bio/corollary-python).
- **From a coding agent**: the [skill](skills/corollary-science/SKILL.md) in this repository teaches Claude Code, or any agent that reads skills, to use this server for choosing and the API for running.

## Without a client

It is JSON-RPC over HTTP, so curl is enough:

```bash
curl -s https://corollary-labs.com/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_scientific_ai","arguments":{"query":"protein-ligand docking","limit":5}}}'
```

[`examples/ask.py`](examples/ask.py) does the same from Python with no dependencies, and prints the result:

```bash
python examples/ask.py search_scientific_ai query="phage annotation"
python examples/ask.py compare_scientific_ai_for_task task="molecular-docking"
python examples/ask.py get_scientific_ai_details ref=esmfold2
```

## Limits

120 requests a minute per address, with bursts of 40. Past that the server answers `429` with a `Retry-After` header.

## Related

- [awesome-ai-for-science](https://github.com/Corollary-Labs-bio/awesome-ai-for-science): the same catalogue as a list, with CSV and JSON
- [Documentation](https://corollary-labs.com/developers/docs/mcp)

Corollary is a non-commercial research demonstrator, free to use and provided without warranty. Licence notes in results are a reading aid, not legal advice. The files in this repository are under the MIT licence; the server itself is a hosted service.
