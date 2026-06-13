# Optional MCP Server

This folder contains a read-only MCP server template that exposes the project lifecycle checklists and prompts as MCP resources/prompts.

Use this when your AI client supports MCP and you want the guide to be available as structured context instead of manually pasting markdown.

## Install

```bash
cd mcp
npm install
npm run build
npm start
```

## Example Client Config

```json
{
  "mcpServers": {
    "adghost-lily": {
      "command": "node",
      "args": ["/absolute/path/to/adghost-lily/mcp/dist/index.js"]
    }
  }
}
```

## Security Note

This server is intentionally read-only. It exposes local markdown resources and prompts. Do not add shell-execution tools unless you fully understand the risk.
