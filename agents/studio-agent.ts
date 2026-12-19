
import {
  createOmega,
  createProviderFromModel,
  SkillRegistry,
  ToolRegistry,
  type AgentSpec
} from "@future-agi/omega-core";

import { readFileSync } from "node:fs";


import { scaffoldTools } from "./tools.ts";
import { scaffoldSkills } from "./skills.ts";
const agentJson = JSON.parse(
  readFileSync(
    new URL("./omega.agent.json", import.meta.url),
    "utf8"
  )
);

const agent = agentJson as AgentSpec;
// Register tools
const tools = new ToolRegistry();

for (const item of scaffoldTools) {
  tools.register(item);
}

// Register skills
const skills = new SkillRegistry();

for (const item of scaffoldSkills) {
  skills.register(item);
}

// Create Omega application
export const app = createOmega({
  agents: [agent],
  defaultAgent: agent.id,
  providers: [
    createProviderFromModel(agent.model)
  ],
  tools,
  skills
});

export { agent };
