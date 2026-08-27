import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const tenantRouter = Router();

// GET /api/tenant - Get current tenant profile
tenantRouter.get('/', (req: Request, res: Response) => {
  try {
    const tenant = dbService.getTenant();
    res.json({ success: true, data: tenant });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// PUT /api/tenant - Update tenant profile
tenantRouter.put('/', (req: Request, res: Response) => {
  try {
    const updates = req.body;
    const updatedTenant = dbService.updateTenant(updates);
    res.json({ success: true, data: updatedTenant, message: 'Tenant profile updated successfully' });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
