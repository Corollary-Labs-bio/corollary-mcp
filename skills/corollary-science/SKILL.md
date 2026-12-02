---
name: corollary-science
description: Choose and run open scientific AI models and bioinformatics tools through Corollary. Use when the user asks which model or tool fits a biology or chemistry task (protein structure prediction, protein design, docking, antibodies, genomics, single-cell, ADMET, phage or CRISPR analysis), what a model's licence allows, where to run a model without a GPU, or wants a model run or a scientific analysis done from code.
---

# Corollary for scientific work

Corollary (https://corollary-labs.com) is an AI research agent for scientific discovery with a public catalogue of open scientific AI models, bioinformatics programs, databases and nf-core pipelines. Two interfaces matter here:

1. **The MCP server** finds and explains. No key, read-only.
2. **The developer API** runs things. Needs `COROLLARY_API_KEY` and spends the user's credits.

Never invent a model's licence, inputs or availability from memory. Look it up.

## Choosing: the MCP server

If the `corollary` MCP server is connected, use its tools. If it is not, offer to add it:

```bash
claude mcp add --transport http corollary https://corollary-labs.com/mcp
```

or call it directly with curl (JSON-RPC, `Accept: application/json, text/event-stream`).

| The user wants | Tool |
|---|---|
| A model or tool for a task, or to know whether something exists | `search_scientific_ai` (`query`, optional `kind`: model, dataset, software, database, pipeline) |
| Everything about one entry: how it works, limits, citation, licence | `get_scientific_ai_details` (`ref`: name, id or page URL) |
| To choose between the options for a task | `compare_scientific_ai_for_task` (`task`) |
| An analysis done end to end, such as annotating a phage genome | `how_to_run_science_task` (`task`) |
| To see what is covered | `list_science_tasks`, `list_scientific_ai_tasks` |

When you report results:

- Give the licence and the commercial-use note exactly as returned. If it says to check the licence, say so; do not round it up to "permitted".
- Say whether each option runs online or is only listed for reference.
- Link the page for each entry you recommend.
- If `compare_scientific_ai_for_task` returns a category that is not the one you asked for, retry with the category's slug from `list_scientific_ai_tasks` (the last part of its URL, for example `protein-design`).

## Running: the developer API

Only when the user wants something run and has a key. Check `COROLLARY_API_KEY` is set; if not, point them to https://corollary-labs.com/developers/keys and stop. Never print the key or write it into a file.

Running spends credits. Before a batch or a long job, read the balance with `GET /api/v1/me` and tell the user what you are about to run.

Base URL `https://corollary-labs.com/api/v1`, header `Authorization: Bearer $COROLLARY_API_KEY`.

**One model.** The id is the last part of the model's page URL.

```bash
curl -s https://corollary-labs.com/api/v1/models/esmfold2 -H "Authorization: Bearer $COROLLARY_API_KEY"   # inputs and outputs
curl -s https://corollary-labs.com/api/v1/models/esmfold2/runs \
  -H "Authorization: Bearer $COROLLARY_API_KEY" -H "Content-Type: application/json" \
  -d '{ "inputs": { "sequence": "MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQ" } }'
```

Always describe the model first and use the input names it declares. A `200` carries the outputs; a `202` carries a `poll_url` to read every few seconds until `status` is no longer `running`.

**A whole analysis.** Hand the question to Corollary's research agent, which plans, runs models and programs on its own machine, queries databases, and returns an answer with sources and files:

```bash
curl -s https://corollary-labs.com/api/v1/runs \
  -H "Authorization: Bearer $COROLLARY_API_KEY" -H "Content-Type: application/json" \
  -d '{ "input": "<the question>", "approvals": "auto" }'
```

Poll `GET /runs/{id}` until `status` is not `running` or `cancelling`. The answer is `output.text`; files are in `output.tool_results[].files[]`, each with a `url` fetched with the same key. Without `"approvals": "auto"` the run can stop with `status: "requires_action"`; show the user `required_action` and send their decision to `POST /runs/{id}/respond`.

If Python is available, the client in https://github.com/Corollary-Labs-bio/corollary-python wraps all of this (`pip install git+https://github.com/Corollary-Labs-bio/corollary-python`, then `corollary run`, `corollary ask`).

## Errors

Errors are `{ "error": { "type", "message" } }`. `insufficient_credits` and `budget_exceeded` (402): stop and tell the user. `rate_limited` (429): wait `Retry-After` seconds. `not_found` on a model: search for the right id rather than guessing another.

## Limits to state plainly

Corollary is a non-commercial research demonstrator. Its results are for research and are not for clinical, diagnostic or safety-critical decisions. Each model keeps its own licence.

Full documentation: https://corollary-labs.com/developers
