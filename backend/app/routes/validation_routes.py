from fastapi import APIRouter, HTTPException
from app.models.schemas import FixCurrencyRequest, MergeVendorRequest
from app.config import get_fx_rate_to_inr
from app.services.db_service import db_service

router = APIRouter(prefix="/api/validation", tags=["Validation"])

@router.get("/records", response_model=dict)
def get_validation_records():
    try:
        records = db_service.get_validation_records()
        return {"success": True, "data": records}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/fix-currency", response_model=dict)
def fix_currency(payload: FixCurrencyRequest):
    try:
        record_id = payload.record_id
        selected_currency = payload.selected_currency
        fx_rate = get_fx_rate_to_inr(selected_currency, 2024)

        existing = next((r for r in db_service.get_validation_records() if r.record_id == record_id), None)
        order_qty = existing.order_quantity if existing and existing.order_quantity else 1.0
        net_price = existing.net_price if existing and existing.net_price else 100.0
        calculated_inr_cr = round((order_qty * net_price * fx_rate) / 10000000.0, 2)

        updated = db_service.update_validation_record(record_id, {
            "issue_flag": 'Passed Clean',
            "action_status": 'Ready',
            "resolved": True,
            "raw_currency": selected_currency,
            "amount": payload.converted_amount or (order_qty * net_price),
            "fx_rate_applied": fx_rate,
            "inr_crores": calculated_inr_cr
        })

        if not updated:
            raise HTTPException(status_code=404, detail="Record not found")

        return {
            "success": True,
            "message": f"Record {record_id} normalized to base currency {selected_currency}",
            "data": updated
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/merge-vendor", response_model=dict)
def merge_vendor(payload: MergeVendorRequest):
    try:
        record_id = payload.record_id
        master_id = payload.master_vendor_id
        master_name = payload.master_vendor_name or "Master Supplier"

        updated = db_service.update_validation_record(record_id, {
            "vendor_name": f"{master_name} ({master_id})",
            "issue_flag": "Passed Clean",
            "action_status": "Ready",
            "resolved": True
        })

        if not updated:
            raise HTTPException(status_code=404, detail="Record not found")

        return {
            "success": True,
            "message": f"Record {record_id} mapped to Master Supplier {master_id}",
            "data": updated
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/blanket-fix", response_model=dict)
def apply_blanket_fixes():
    try:
        records = db_service.apply_blanket_validation_fixes()
        return {
            "success": True,
            "message": "Blanket AI Fixes Applied: 100% of vendor entities & currency rates reconciled under INR Crores",
            "data": records
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/reset", response_model=dict)
def reset_validation_records():
    try:
        records = db_service.reset_validation_records()
        return {
            "success": True,
            "message": "Validation records reset to initial pre-check state",
            "data": records
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
