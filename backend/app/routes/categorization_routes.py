from fastapi import APIRouter, HTTPException
from app.models.schemas import ReassignRequest
from app.services.db_service import db_service
from app.services.ai_service import AIService

router = APIRouter(prefix="/api/categorization", tags=["Categorization"])

@router.get("/categories", response_model=dict)
def get_categories():
    try:
        categories = db_service.get_categories()
        return {"success": True, "data": categories}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/line-items", response_model=dict)
def get_line_items():
    try:
        items = db_service.get_line_items()
        return {"success": True, "data": items}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/confirm/{mapping_id}", response_model=dict)
def confirm_line_item(mapping_id: str):
    try:
        confirmed = db_service.confirm_line_item(mapping_id)
        if not confirmed:
            raise HTTPException(status_code=404, detail="Mapping not found")
        return {
            "success": True,
            "message": f"UNSPSC mapping {mapping_id} confirmed and locked into QUA taxonomy",
            "data": confirmed
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/reassign", response_model=dict)
def reassign_line_item(payload: ReassignRequest):
    try:
        updated = db_service.reassign_line_item(
            mapping_id=payload.mapping_id,
            code=payload.unspsc_code,
            name=payload.unspsc_category_name,
            bucket=payload.core_bucket
        )
        if not updated:
            raise HTTPException(status_code=404, detail="Mapping not found")
        return {
            "success": True,
            "message": f"Taxonomy re-assigned to UNSPSC {payload.unspsc_code} ({payload.core_bucket})",
            "data": updated
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/run-ai", response_model=dict)
def run_ai_categorization():
    try:
        updated_items = AIService.run_batch_ai_categorization()
        return {
            "success": True,
            "message": "Batch AI Categorization & UNSPSC taxonomy classification complete",
            "data": updated_items
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
