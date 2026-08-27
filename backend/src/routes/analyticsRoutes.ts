import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const analyticsRouter = Router();

// GET /api/analytics/vendor-rankings - 36-Month Volatility & Price Creep Rankings
analyticsRouter.get('/vendor-rankings', (req: Request, res: Response) => {
  try {
    const rankings = dbService.getVendorRankings();
    res.json({ success: true, data: rankings });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
