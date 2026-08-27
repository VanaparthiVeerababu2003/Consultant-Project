from datetime import datetime
from fastapi import APIRouter, HTTPException
from app.services.db_service import db_service

router = APIRouter(prefix="/api/reports", tags=["Executive Reports"])

@router.get("/executive-summary", response_model=dict)
def get_executive_summary():
    try:
        tenant = db_service.get_tenant()
        opportunities = db_service.get_opportunities()
        categories = db_service.get_categories()
        vendor_rankings = db_service.get_vendor_rankings()

        total_savings = sum(o.est_savings_inr_cr or 0.0 for o in opportunities)
        high_risk_count = sum(1 for v in vendor_rankings if v.risk_status == 'HIGH CREEP')

        return {
            "success": True,
            "data": {
                "report_id": f"REP-EXEC-{int(datetime.utcnow().timestamp() * 1000)}",
                "generated_at": datetime.utcnow().isoformat(),
                "tenant_id": tenant.tenant_id,
                "enterprise_name": tenant.enterprise_name,
                "evaluated_spend_inr_cr": tenant.total_spend_evaluated_inr or 732.41,
                "total_opportunities_count": len(opportunities),
                "total_potential_savings_inr_cr": round(total_savings, 2),
                "high_risk_leakage_vendors": high_risk_count,
                "categories_analyzed": len(categories),
                "opportunities": opportunities,
                "categories": categories
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
