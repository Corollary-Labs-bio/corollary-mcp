# Skill: corollary-science

An Agent Skill (a folder with a `SKILL.md`) that teaches a coding agent to use Corollary: the MCP server to choose a scientific model or tool, and the developer API to run it.

Install it for Claude Code by copying the folder into your skills directory:

```bash
git clone https://github.com/Corollary-Labs-bio/corollary-mcp
cp -r corollary-mcp/skills/corollary-science ~/.claude/skills/        # for you, everywhere
# or: cp -r corollary-mcp/skills/corollary-science .claude/skills/    # for one project
```

Then connect the server it uses:

```bash
claude mcp add --transport http corollary https://corollary-labs.com/mcp
```

Choosing needs no key. Running needs `COROLLARY_API_KEY`, from https://corollary-labs.com/developers/keys.
