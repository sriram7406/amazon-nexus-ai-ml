import fs from "node:fs/promises";

export interface InventoryAnalysisResult {
  agent: string;
  timestamp: string;
  data: {
    lowStockSkus: string[];
    overstockSkus: string[];
    reorderActionRequired: string[];
    supplyRiskSummary: string;
  };
  provenance: string;
}

export async function runInventoryIntelligence(): Promise<InventoryAnalysisResult> {
  let inventory: any[] = [];
  try {
    const raw = await fs.readFile("data/inventory.json", "utf-8");
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed?.inventory)) {
      inventory = parsed.inventory;
    }
  } catch {
    inventory = [];
  }

  const lowStockSkus: string[] = [];
  const overstockSkus: string[] = [];
  const reorderActionRequired: string[] = [];

  for (const item of inventory) {
    if (!item?.sku) continue;
    if (item?.stockStatus === "low_stock") lowStockSkus.push(item.sku);
    if (item?.stockStatus === "overstock") overstockSkus.push(item.sku);
    if (item?.reorderRecommended) reorderActionRequired.push(item.sku);
  }

  return {
    agent: "Inventory Intelligence Agent",
    timestamp: new Date().toISOString(),
    data: {
      lowStockSkus,
      overstockSkus,
      reorderActionRequired,
      supplyRiskSummary: inventory.length > 0
        ? "Review stock levels against reorder thresholds to prevent stockouts."
        : "No inventory records available for analysis."
    },
    provenance: "Loaded and analyzed data/inventory.json"
  };
}
