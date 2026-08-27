import { Router, Request, Response } from 'express';
import { dbService } from '../services/dbService.js';
import { getFxRateToINR } from '../config.js';

export const validationRouter = Router();

// GET /api/validation/records - Get all pre-check validation records
validationRouter.get('/records', (req: Request, res: Response) => {
  try {
    const records = dbService.getValidationRecords();
    res.json({ success: true, data: records });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/validation/fix-currency - Fix missing/invalid currency code
validationRouter.post('/fix-currency', (req: Request, res: Response): any => {
  try {
    const { record_id, selected_currency, converted_amount } = req.body;
    if (!record_id || !selected_currency) {
      return res.status(400).json({ success: false, message: 'Missing record_id or selected_currency' });
    }

    const fxRate = getFxRateToINR(selected_currency, 2024);
    const existing = dbService.getValidationRecords().find((r) => r.record_id === record_id);
    const orderQty = existing?.order_quantity || 1;
    const netPrice = existing?.net_price || 100;
    const calculatedInrCrores = Number(((orderQty * netPrice * fxRate) / 10000000).toFixed(2));

    const updated = dbService.updateValidationRecord(record_id, {
      issue_flag: 'Passed Clean',
      action_status: 'Ready',
      resolved: true,
      raw_currency: selected_currency,
      amount: converted_amount || orderQty * netPrice,
      fx_rate_applied: fxRate,
      inr_crores: calculatedInrCrores
    });

    if (!updated) {
      return res.status(404).json({ success: false, message: 'Record not found' });
    }

    return res.json({
      success: true,
      message: `Record ${record_id} normalized to base currency ${selected_currency}`,
      data: updated
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/validation/merge-vendor - Merge unmapped vendor into Master Supplier ID
validationRouter.post('/merge-vendor', (req: Request, res: Response): any => {
  try {
    const { record_id, master_vendor_id, master_vendor_name } = req.body;
    if (!record_id || !master_vendor_id) {
      return res.status(400).json({ success: false, message: 'Missing record_id or master_vendor_id' });
    }

    const updated = dbService.updateValidationRecord(record_id, {
      vendor_name: `${master_vendor_name || 'Master Supplier'} (${master_vendor_id})`,
      issue_flag: 'Passed Clean',
      action_status: 'Ready',
      resolved: true
    });

    if (!updated) {
      return res.status(404).json({ success: false, message: 'Record not found' });
    }

    return res.json({
      success: true,
      message: `Record ${record_id} mapped to Master Supplier ${master_vendor_id}`,
      data: updated
    });
  } catch (error: any) {
    return res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/validation/blanket-fix - Apply 1-click AI blanket remediation
validationRouter.post('/blanket-fix', (req: Request, res: Response) => {
  try {
    const records = dbService.applyBlanketValidationFixes();
    res.json({
      success: true,
      message: 'Blanket AI Fixes Applied: 100% of vendor entities & currency rates reconciled under INR Crores',
      data: records
    });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});

// POST /api/validation/reset - Reset validation records to pre-check default
validationRouter.post('/reset', (req: Request, res: Response) => {
  try {
    const records = dbService.resetValidationRecords();
    res.json({
      success: true,
      message: 'Validation records reset to initial pre-check state',
      data: records
    });
  } catch (error: any) {
    res.status(500).json({ success: false, message: error.message });
  }
});
