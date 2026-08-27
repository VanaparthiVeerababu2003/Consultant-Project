import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';
import { AICategorizationService } from '../services/aiCategorizationService.js';

export const categorizationRouter = Router();

// GET /api/categorization/categories - Get spend categories summary
categorizationRouter.get('/categories', (req: Request, res: Response) => {
  try {
    const categories = dbService.getCategories();
    res.json({ success: true, data: categories });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// GET /api/categorization/line-items - Get line items with UNSPSC mappings
categorizationRouter.get('/line-items', (req: Request, res: Response) => {
  try {
    const items = dbService.getLineItems();
    res.json({ success: true, data: items });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/categorization/confirm/:mappingId - Confirm line item taxonomy
categorizationRouter.post('/confirm/:mappingId', (req: Request, res: Response): any => {
  try {
    const { mappingId } = req.params;
    const confirmed = dbService.confirmLineItem(mappingId);
    if (!confirmed) {
      return res.status(404).json({ success: false, message: 'Mapping not found' });
    }
    return res.json({
      success: true,
      message: `UNSPSC mapping ${mappingId} confirmed and locked into taxonomy`,
      data: confirmed
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/categorization/reassign - Reassign taxonomy mapping
categorizationRouter.post('/reassign', (req: Request, res: Response): any => {
  try {
    const { mapping_id, unspsc_code, unspsc_category_name, core_bucket } = req.body;
    if (!mapping_id || !unspsc_code || !unspsc_category_name) {
      return res.status(400).json({ success: false, message: 'Missing required reassignment fields' });
    }

    const updated = dbService.reassignLineItem(mapping_id, unspsc_code, unspsc_category_name, core_bucket);
    if (!updated) {
      return res.status(404).json({ success: false, message: 'Mapping not found' });
    }

    return res.json({
      success: true,
      message: `Taxonomy re-assigned to UNSPSC ${unspsc_code} (${core_bucket})`,
      data: updated
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/categorization/run-ai - Trigger AI classification engine
categorizationRouter.post('/run-ai', (req: Request, res: Response) => {
  try {
    const updatedItems = AICategorizationService.runBatchAICategorization();
    res.json({
      success: true,
      message: 'Batch AI Categorization and UNSPSC mapping complete',
      data: updatedItems
    });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
