import { readFileSync, readdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  ListResourcesRequestSchema,
  ReadResourceRequestSchema,
  ListPromptsRequestSchema,
  GetPromptRequestSchema
} from "@modelcontextprotocol/sdk/types.js";

const __dirname = dirname(fileURLToPath(import.meta.url));
const repoRoot = join(__dirname, "..", "..", "..");
const referencesDir = join(repoRoot, "references");
const skillPath = join(repoRoot, "skills", "adghost-lily", "SKILL.md");

function readText(path: string): string {
  return readFileSync(path, "utf8");
}

function referenceResources() {
  const files = readdirSync(referencesDir).filter((file) => file.endsWith(".md"));
  return files.map((file) => ({
    uri: `project-lifecycle://references/${file}`,
    name: file,
    description: `Project lifecycle reference: ${file}`,
    mimeType: "text/markdown"
  }));
}

const server = new Server(
  { name: "adghost-lily", version: "1.0.0" },
  { capabilities: { resources: {}, prompts: {} } }
);

server.setRequestHandler(ListResourcesRequestSchema, async () => ({
  resources: [
    {
      uri: "project-lifecycle://skill/SKILL.md",
      name: "AdGhost Lily",
      description: "Main skill instructions",
      mimeType: "text/markdown"
    },
    ...referenceResources()
  ]
}));

server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const uri = request.params.uri;

  if (uri === "project-lifecycle://skill/SKILL.md") {
    return { contents: [{ uri, mimeType: "text/markdown", text: readText(skillPath) }] };
  }

  const prefix = "project-lifecycle://references/";
  if (uri.startsWith(prefix)) {
    const file = uri.slice(prefix.length);
    if (!/^[0-9a-zA-Z._-]+\.md$/.test(file)) {
      throw new Error("Invalid reference file name");
    }
    return {
      contents: [{ uri, mimeType: "text/markdown", text: readText(join(referencesDir, file)) }]
    };
  }

  throw new Error(`Unknown resource: ${uri}`);
});

server.setRequestHandler(ListPromptsRequestSchema, async () => ({
  prompts: [
    {
      name: "start_project",
      description: "Start a new software project with reality check, missing decisions, V1 scope, and next artifact.",
      arguments: [{ name: "project", description: "Project idea/context", required: true }]
    },
    {
      name: "final_audit",
      description: "Audit a project before launch or after implementation.",
      arguments: [{ name: "project", description: "Project details and current state", required: true }]
    }
  ]
}));

server.setRequestHandler(GetPromptRequestSchema, async (request) => {
  const project = request.params.arguments?.project ?? "[project details missing]";

  if (request.params.name === "start_project") {
    return {
      messages: [
        {
          role: "user",
          content: {
            type: "text",
            text: `Use Lily. Analyze this project strictly.\n\nProject:\n${project}\n\nReturn: reality check, current stage, missing decisions, V1 scope, risks, and the next artifact prompt.`
          }
        }
      ]
    };
  }

  if (request.params.name === "final_audit") {
    return {
      messages: [
        {
          role: "user",
          content: {
            type: "text",
            text: `Use Lily. Perform a final project audit.\n\nProject:\n${project}\n\nReturn: launch verdict, critical/high/medium/low issues, what to remove, what to rebuild, what to keep, 7-day plan, and 30-day plan.`
          }
        }
      ]
    };
  }

  throw new Error(`Unknown prompt: ${request.params.name}`);
});

const transport = new StdioServerTransport();
await server.connect(transport);
