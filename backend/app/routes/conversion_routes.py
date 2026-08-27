from fastapi import APIRouter, HTTPException
from app.services.db_service import db_service

router = APIRouter(prefix="/api/conversion", tags=["Conversion Matrix"])

@router.get("/stages", response_model=dict)
def get_funnel_stages():
    try:
        stages = db_service.get_funnel_stages()
        return {"success": True, "data": stages}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/stages/{phase_num}", response_model=dict)
def update_funnel_stage(phase_num: int, payload: dict):
    try:
        updated = db_service.update_funnel_stage(phase_num, payload)
        if not updated:
            raise HTTPException(status_code=404, detail=f"Phase {phase_num} not found")
        return {
            "success": True,
            "message": f"Phase {phase_num} updated successfully",
            "data": updated
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
