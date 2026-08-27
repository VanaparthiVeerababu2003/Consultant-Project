from fastapi import APIRouter, HTTPException
from app.models.schemas import TenantMaster
from app.services.db_service import db_service

router = APIRouter(prefix="/api/tenant", tags=["Tenant"])

@router.get("", response_model=dict)
def get_tenant():
    try:
        tenant = db_service.get_tenant()
        return {"success": True, "data": tenant}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("", response_model=dict)
def update_tenant(payload: dict):
    try:
        updated = db_service.update_tenant(payload)
        return {"success": True, "data": updated, "message": "Tenant profile updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
