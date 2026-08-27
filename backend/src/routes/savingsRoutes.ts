import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const savingsRouter = Router();

// GET /api/savings/opportunities - Get all identified savings opportunities
savingsRouter.get('/opportunities', (req: Request, res: Response) => {
  try {
    const opps = dbService.getOpportunities();
    res.json({ success: true, data: opps });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/savings/push-procpx - Push opportunity to proCPX sourcing engine
savingsRouter.post('/push-procpx', (req: Request, res: Response): any => {
  try {
    const { opp_id, rfq_title, target_suppliers, auction_type } = req.body;
    if (!opp_id) {
      return res.status(400).json({ success: false, message: 'Missing opp_id' });
    }

    const updated = dbService.updateOpportunityStatus(opp_id, 'Pushed to proCPX');
    if (!updated) {
      return res.status(404).json({ success: false, message: 'Opportunity not found' });
    }

    return res.json({
      success: true,
      message: `Opportunity ${opp_id} successfully pushed to proCPX Sourcing Engine`,
      data: {
        opportunity: updated,
        deployment: {
          rfq_id: `RFQ-${Date.now().toString().slice(-6)}`,
          rfq_title: rfq_title || updated.title,
          target_suppliers: target_suppliers || ['Incumbent Supplier', '2 Verified Market Competitors'],
          auction_type: auction_type || 'Reverse Dynamic e-Auction',
          deployed_at: new Date().toISOString()
        }
      }
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/savings/push-dpsnxt - Push opportunity to DPS NXT rate card engine
savingsRouter.post('/push-dpsnxt', (req: Request, res: Response): any => {
  try {
    const { opp_id, rate_card_rules, index_pegging_code } = req.body;
    if (!opp_id) {
      return res.status(400).json({ success: false, message: 'Missing opp_id' });
    }

    const updated = dbService.updateOpportunityStatus(opp_id, 'Pushed to DPS NXT');
    if (!updated) {
      return res.status(404).json({ success: false, message: 'Opportunity not found' });
    }

    return res.json({
      success: true,
      message: `Rate cards & index pegging deployed to DPS NXT for Opportunity ${opp_id}`,
      data: {
        opportunity: updated,
        deployment: {
          rate_card_id: `RC-NXT-${Date.now().toString().slice(-5)}`,
          index_pegged: index_pegging_code || 'ICIS-POLYMER-INDEX',
          rules: rate_card_rules || 'Quarterly retrospective true-ups enabled',
          deployed_at: new Date().toISOString()
        }
      }
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});
