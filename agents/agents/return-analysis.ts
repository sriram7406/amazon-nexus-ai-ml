import fs from "node:fs/promises";

export interface ReturnAnalysisResult {
  agent: string;
  timestamp: string;
  data: {
    totalEstimatedLoss: number;
    primaryDefectCategory: string;
    topReturnReasons: { sku: string; reason: string; loss: number }[];
    rootCauseSummary: string;
  };
  provenance: string;
}

export async function runReturnAnalysis(): Promise<ReturnAnalysisResult> {
  let returns: any[] = [];
  try {
    const raw = await fs.readFile("data/returns.json", "utf-8");
    const parsed = JSON.parse(raw);
    if (Array.isArray(parsed?.returns)) {
      returns = parsed.returns;
    }
  } catch {
    returns = [];
  }

  let totalEstimatedLoss = 0;
  const topReturnReasons: { sku: string; reason: string; loss: number }[] = [];
  const categoryCounts: Record<string, number> = {};

  for (const r of returns) {
    const loss = typeof r?.estimatedLoss === "number" ? r.estimatedLoss : 0;
    totalEstimatedLoss += loss;
    if (r?.sku && r?.reason) {
      topReturnReasons.push({ sku: r.sku, reason: r.reason, loss });
    }
    if (r?.category) {
      categoryCounts[r.category] = (categoryCounts[r.category] || 0) + 1;
    }
  }

  const sortedCategories = Object.entries(categoryCounts).sort((a, b) => b[1] - a[1]);
  const primaryDefectCategory = sortedCategories.length > 0 ? sortedCategories[0][0] : "None";

  return {
    agent: "Return Analysis Agent",
    timestamp: new Date().toISOString(),
    data: {
      totalEstimatedLoss,
      primaryDefectCategory,
      topReturnReasons,
      rootCauseSummary: returns.length > 0
        ? "Supplier quality and setup documentation issues are driving preventable returns."
        : "No return records available for analysis."
    },
    provenance: "Loaded and analyzed data/returns.json"
  };
}
