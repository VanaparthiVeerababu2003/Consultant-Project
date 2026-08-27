import { Router, Request, Response } from 'express';
import multer from 'multer';
import { dbService } from '../services/dbService.js';
import { ETLService } from '../services/etlService.js';

export const ingestionRouter = Router();

// Configure multer in-memory storage
const upload = multer({
  storage: multer.memoryStorage(),
  limits: { fileSize: 100 * 1024 * 1024 } // 100MB limit
});

// GET /api/ingestion/queue - Get ingestion queue
ingestionRouter.get('/queue', (req: Request, res: Response) => {
  try {
    const queue = dbService.getIngestionQueue();
    res.json({ success: true, data: queue });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/ingestion/upload - Upload file and trigger ETL calculation
ingestionRouter.post('/upload', upload.single('file'), (req: Request, res: Response): any => {
  try {
    const file = req.file;
    if (!file) {
      return res.status(400).json({ success: false, message: 'No file uploaded' });
    }

    const tenantId = (req.body.tenant_id as string) || dbService.getTenant().tenant_id;
    const result = ETLService.processFileBuffer(
      file.buffer,
      file.originalname,
      file.size,
      tenantId
    );

    // Update tenant evaluated spend
    dbService.updateTenant({
      total_spend_evaluated_inr: result.totalSpendInrCr,
      total_spend_evaluated: Math.round((result.totalSpendInrCr * 10000000) / 83.8)
    });

    return res.status(200).json({
      success: true,
      message: `File "${file.originalname}" processed successfully`,
      data: {
        doc: result.doc,
        records_count: result.recordsCount,
        total_spend_inr_cr: result.totalSpendInrCr,
        sample_validation_records: result.sampleValidationRecords
      }
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// DELETE /api/ingestion/:docId - Remove document
ingestionRouter.delete('/:docId', (req: Request, res: Response): any => {
  try {
    const { docId } = req.params;
    const deleted = dbService.deleteIngestionDoc(docId);
    if (!deleted) {
      return res.status(404).json({ success: false, message: 'Document not found' });
    }
    return res.json({ success: true, message: `Document ${docId} deleted successfully` });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});
