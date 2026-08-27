import { Router, Request, Response } from 'express';
import { AICategorizationService } from '../services/aiCategorizationService.js';

export const unspscRouter = Router();

// GET /api/unspsc/search?q=query&limit=20
unspscRouter.get('/search', (req: Request, res: Response) => {
  try {
    const q = (req.query.q as string) || '';
    const limit = req.query.limit ? parseInt(req.query.limit as string, 10) : 25;
    const results = AICategorizationService.searchUnspsc(q, limit);
    res.json({ success: true, count: results.length, data: results });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// GET /api/unspsc/dictionary
unspscRouter.get('/dictionary', (req: Request, res: Response) => {
  try {
    const dict = AICategorizationService.loadUnspscDictionary();
    res.json({ success: true, count: Object.keys(dict).length, data: dict });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
