import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';

export const conversionRouter = Router();

// GET /api/conversion/stages - Get SaaS Conversion Funnel stages
conversionRouter.get('/stages', (req: Request, res: Response) => {
  try {
    const stages = dbService.getFunnelStages();
    res.json({ success: true, data: stages });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// PUT /api/conversion/stages/:phaseNum - Update funnel phase
conversionRouter.put('/stages/:phaseNum', (req: Request, res: Response): any => {
  try {
    const phaseNum = parseInt(req.params.phaseNum, 10);
    const updates = req.body;

    const updated = dbService.updateFunnelStage(phaseNum, updates);
    if (!updated) {
      return res.status(404).json({ success: false, message: `Phase ${phaseNum} not found` });
    }

    return res.json({
      success: true,
      message: `Phase ${phaseNum} updated successfully`,
      data: updated
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});
