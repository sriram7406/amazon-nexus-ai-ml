import { fileURLToPath } from "node:url";
import { resolve } from "node:path";
import { runCustomerIntelligence } from "./agents/customer-intelligence.ts";
import type { CustomerAnalysisResult } from "./agents/customer-intelligence.ts";

import { runProductIntelligence } from "./agents/product-intelligence.ts";
import type { ProductAnalysisResult } from "./agents/product-intelligence.ts";

import { runReturnAnalysis } from "./agents/return-analysis.ts";
import type { ReturnAnalysisResult } from "./agents/return-analysis.ts";

import { runInventoryIntelligence } from "./agents/inventory-intelligence.ts";
import type { InventoryAnalysisResult } from "./agents/inventory-intelligence.ts";
export interface EcommerceIntelligenceReport {
  timestamp: string;
  executiveSummary: string;
  customerIntelligence: CustomerAnalysisResult | { error: string };
  productIntelligence: ProductAnalysisResult | { error: string };
  returnAnalysis: ReturnAnalysisResult | { error: string };
  inventoryIntelligence: InventoryAnalysisResult | { error: string };
  actionableRecommendations: string[];
}

export async function runNexusAiOrchestrator(): Promise<EcommerceIntelligenceReport> {
  const timestamp = new Date().toISOString();

  // Execute all four specialist agents in parallel with individual error handling
  const [customerResult, productResult, returnResult, inventoryResult] = await Promise.all([
    runCustomerIntelligence().catch((err) => ({ error: err instanceof Error ? err.message : String(err) })),
    runProductIntelligence().catch((err) => ({ error: err instanceof Error ? err.message : String(err) })),
    runReturnAnalysis().catch((err) => ({ error: err instanceof Error ? err.message : String(err) })),
    runInventoryIntelligence().catch((err) => ({ error: err instanceof Error ? err.message : String(err) }))
  ]);

  const recommendations: string[] = [];

  // Compile recommendations from customer analysis
  if (!("error" in customerResult)) {
    recommendations.push(...customerResult.data.recommendations);
  }

  // Compile recommendations from product intelligence
  if (!("error" in productResult)) {
    recommendations.push(`Product Action: ${productResult.data.actionableInsight}`);
  }

  // Compile recommendations from return analysis
  if (!("error" in returnResult)) {
    recommendations.push(`Return Action: Address defect category '${returnResult.data.primaryDefectCategory}' driving $${returnResult.data.totalEstimatedLoss} in losses.`);
  }

  // Compile recommendations from inventory intelligence
  if (!("error" in inventoryResult)) {
    if (inventoryResult.data.reorderActionRequired.length > 0) {
      recommendations.push(`Inventory Action: Immediately reorder SKUs: ${inventoryResult.data.reorderActionRequired.join(", ")}.`);
    }
  }

  const executiveSummary = `NexusAI E-commerce Intelligence Report compiled at ${timestamp}. Integrated insights across Customer LTV, Product Margins, Return Losses, and Inventory Stock Levels.`;

  return {
    timestamp,
    executiveSummary,
    customerIntelligence: customerResult,
    productIntelligence: productResult,
    returnAnalysis: returnResult,
    inventoryIntelligence: inventoryResult,
    actionableRecommendations: recommendations
  };
}

// Allow direct execution for verification
const isDirectExecution = process.argv[1] ? fileURLToPath(import.meta.url) === resolve(process.argv[1]) : false;

if (isDirectExecution) {
  runNexusAiOrchestrator()
    .then((report) => {
      console.log(JSON.stringify(report, null, 2));
    })
    .catch((err) => {
      console.error("Orchestrator execution failed:", err);
      process.exit(1);
    });
}
