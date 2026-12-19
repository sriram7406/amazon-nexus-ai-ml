
import fs from "node:fs/promises";

export interface CustomerAnalysisResult {
  agent: string;
  timestamp: string;
  data: {
    segmentSummary: {
      enterpriseCount: number;
      smbHighRiskCount: number;
    };
    averageLtv: number;
    churnRiskBreakdown: {
      low: number;
      medium: number;
      high: number;
    };
    customerRanking: {
      id: string;
      name: string;
      segment: string;
      ltvScore: number;
      churnRisk: string;
      supportTickets: number;
      priority: string;
    }[];
    highPriorityCustomers: string[];
    averageSupportTickets: number;
    recommendations: string[];
  };
  provenance: string;
}

export async function runCustomerIntelligence(): Promise<CustomerAnalysisResult> {
  let customers: any[] = [];

  try {
    const raw = await fs.readFile("data/customers.json", "utf-8");
    const parsed = JSON.parse(raw);

    if (Array.isArray(parsed?.customers)) {
      customers = parsed.customers;
    }
  } catch (error) {
    throw new Error(
      `Unable to load customer data: ${
        error instanceof Error ? error.message : String(error)
      }`
    );
  }

  const churnBreakdown = {
    low: 0,
    medium: 0,
    high: 0
  };

  let totalLtv = 0;
  let totalTickets = 0;
  let enterpriseCount = 0;
  let smbHighRiskCount = 0;

  const customerRanking = customers.map((c) => {
    const ltv = typeof c.ltvScore === "number" ? c.ltvScore : 0;
    const tickets =
      typeof c.supportTickets === "number" ? c.supportTickets : 0;

    const churnRisk = String(c.churnRisk ?? "unknown").toLowerCase();

    totalLtv += ltv;
    totalTickets += tickets;

    if (churnRisk in churnBreakdown) {
      churnBreakdown[churnRisk as keyof typeof churnBreakdown]++;
    }

    if (c.segment === "Enterprise") enterpriseCount++;

    if (c.segment === "SMB" && churnRisk === "high") {
      smbHighRiskCount++;
    }

    let priority = "Normal";

    if (churnRisk === "high" && ltv >= 60) {
      priority = "Critical";
    } else if (churnRisk === "high" || tickets >= 7) {
      priority = "High";
    } else if (churnRisk === "medium" || tickets >= 4) {
      priority = "Medium";
    }

    return {
      id: String(c.id ?? "Unknown"),
      name: String(c.name ?? "Unknown"),
      segment: String(c.segment ?? "Unknown"),
      ltvScore: ltv,
      churnRisk,
      supportTickets: tickets,
      priority
    };
  });

  customerRanking.sort((a, b) => {
    const priorityOrder: Record<string, number> = {
      Critical: 4,
      High: 3,
      Medium: 2,
      Normal: 1
    };

    return (
      priorityOrder[b.priority] - priorityOrder[a.priority] ||
      b.ltvScore - a.ltvScore
    );
  });

  const highPriorityCustomers = customerRanking
    .filter((c) => c.priority === "Critical" || c.priority === "High")
    .map((c) => c.name);

  const recommendations: string[] = [];

  for (const customer of customerRanking) {
    if (customer.priority === "Critical" || customer.priority === "High") {
      recommendations.push(
        `Prioritize ${customer.name}: ${customer.churnRisk} churn risk, ` +
        `${customer.supportTickets} support tickets, and LTV score ${customer.ltvScore}.`
      );
    }
  }

  if (enterpriseCount > 0) {
    recommendations.push(
      "Maintain Enterprise retention through proactive account management and loyalty incentives."
    );
  }

  if (customers.length === 0) {
    recommendations.push("No customer records available for analysis.");
  }

  return {
    agent: "Customer Intelligence Agent",
    timestamp: new Date().toISOString(),
    data: {
      segmentSummary: {
        enterpriseCount,
        smbHighRiskCount
      },
      averageLtv:
        customers.length > 0
          ? Number((totalLtv / customers.length).toFixed(1))
          : 0,
      churnRiskBreakdown: churnBreakdown,
      customerRanking,
      highPriorityCustomers,
      averageSupportTickets:
        customers.length > 0
          ? Number((totalTickets / customers.length).toFixed(1))
          : 0,
      recommendations
    },
    provenance: "Loaded and analyzed data/customers.json"
  };
}
