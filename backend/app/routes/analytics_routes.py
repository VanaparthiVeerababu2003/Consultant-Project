from fastapi import APIRouter, HTTPException
from app.services.db_service import db_service

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])

@router.get("/vendor-rankings", response_model=dict)
def get_vendor_rankings():
    try:
        rankings = db_service.get_vendor_rankings()
        return {"success": True, "data": rankings}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/market-indices", response_model=dict)
def get_market_indices():
    try:
        indices = db_service.get_market_indices()
        return {"success": True, "data": indices}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/trend-summary", response_model=dict)
def get_trend_summary():
    try:
        return {
            "success": True,
            "data": {
                "evaluation_horizon": "36-Month Continuous Trend",
                "market_index_movement_pct": -4.2,
                "actual_vendor_invoiced_price_pct": +8.5,
                "identified_unjustified_price_creep_usd": 2450000.0,
                "identified_unjustified_price_creep_inr_cr": 20.53,
                "high_risk_vendors_count": len([v for v in db_service.get_vendor_rankings() if v.risk_status == "HIGH CREEP"]),
                "review_vendors_count": len([v for v in db_service.get_vendor_rankings() if v.risk_status == "REVIEW"]),
                "aligned_vendors_count": len([v for v in db_service.get_vendor_rankings() if v.risk_status == "ALIGNED"])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
