import fs from "node:fs/promises";

export interface ProductAnalysisResult {
  agent: string;
  timestamp: string;
  data: {
    topPerformers: string[];
    underperformingSkus: string[];
    averageMargin: number;
    actionableInsight: string;
  };
  provenance: string;
}

export async function runProductIntelligence(): Promise<ProductAnalysisResult> {
  let products: any[] = [];
  try {
    const raw = await fs.readFile("data/products.json", "utf-8");
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed?.products)) {
      products = parsed.products;
    }
  } catch {
    products = [];
  }

  const topPerformers: string[] = [];
  const underperformingSkus: string[] = [];
  let totalMargin = 0;

  for (const p of products) {
    const margin = typeof p?.margin === "number" ? p.margin : 0;
    totalMargin += margin;
    if (p?.performanceTier?.toLowerCase() === "top" && p?.sku) topPerformers.push(p.sku);
    if (p?.performanceTier?.toLowerCase() === "underperforming" && p?.sku) underperformingSkus.push(p.sku);
  }

  const averageMargin = products.length > 0 ? Number((totalMargin / products.length * 100).toFixed(1)) : 0;

  return {
    agent: "Product Intelligence Agent",
    timestamp: new Date().toISOString(),
    data: {
      topPerformers,
      underperformingSkus,
      averageMargin,
      actionableInsight: products.length > 0
        ? "Review underperforming SKUs with low conversion and high return friction; reallocate marketing budget to top performers."
        : "No product records available for analysis."
    },
    provenance: "Loaded and analyzed data/products.json"
  };
}
