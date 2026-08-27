import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const reportRouter = Router();

// GET /api/reports/executive-summary - Aggregate executive procurement diagnostic report
reportRouter.get('/executive-summary', (req: Request, res: Response) => {
  try {
    const tenant = dbService.getTenant();
    const opportunities = dbService.getOpportunities();
    const categories = dbService.getCategories();
    const vendorRankings = dbService.getVendorRankings();

    const totalIdentifiedSavings = opportunities.reduce(
      (acc, curr) => acc + (curr.est_savings_inr_cr || 0),
      0
    );

    const highRiskLeakageCount = vendorRankings.filter((v) => v.risk_status === 'HIGH CREEP').length;

    res.json({
      success: true,
      data: {
        report_id: `REP-EXEC-${Date.now()}`,
        generated_at: new Date().toISOString(),
        tenant_id: tenant.tenant_id,
        enterprise_name: tenant.enterprise_name,
        evaluated_spend_inr_cr: tenant.total_spend_evaluated_inr || 732.41,
        total_opportunities_count: opportunities.length,
        total_potential_savings_inr_cr: Number(totalIdentifiedSavings.toFixed(2)),
        high_risk_leakage_vendors: highRiskLeakageCount,
        categories_analyzed: categories.length,
        opportunities,
        categories
      }
    });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
