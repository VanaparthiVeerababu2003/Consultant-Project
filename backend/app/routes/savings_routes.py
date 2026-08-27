from datetime import datetime
from fastapi import APIRouter, HTTPException
from app.models.schemas import PushProCPXRequest, PushDPSNXTRequest
from app.services.db_service import db_service

router = APIRouter(prefix="/api/savings", tags=["Savings Engine"])

@router.get("/opportunities", response_model=dict)
def get_opportunities():
    try:
        opps = db_service.get_opportunities()
        return {"success": True, "data": opps}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/push-procpx", response_model=dict)
def push_to_procpx(payload: PushProCPXRequest):
    try:
        opp_id = payload.opp_id
        updated = db_service.update_opportunity_status(opp_id, 'Pushed to proCPX')
        if not updated:
            raise HTTPException(status_code=404, detail="Opportunity not found")

        return {
            "success": True,
            "message": f"Opportunity {opp_id} successfully pushed to proCPX Sourcing Engine",
            "data": {
                "opportunity": updated,
                "deployment": {
                    "rfq_id": f"RFQ-{int(datetime.utcnow().timestamp()) % 1000000}",
                    "rfq_title": payload.rfq_title or updated.title,
                    "target_suppliers": payload.target_suppliers or ["Incumbent Supplier", "2 Verified Market Competitors"],
                    "auction_type": payload.auction_type or "Reverse Dynamic e-Auction",
                    "deployed_at": datetime.utcnow().isoformat()
                }
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/push-dpsnxt", response_model=dict)
def push_to_dpsnxt(payload: PushDPSNXTRequest):
    try:
        opp_id = payload.opp_id
        updated = db_service.update_opportunity_status(opp_id, 'Pushed to DPS NXT')
        if not updated:
            raise HTTPException(status_code=404, detail="Opportunity not found")

        return {
            "success": True,
            "message": f"Rate cards & index pegging deployed to DPS NXT for Opportunity {opp_id}",
            "data": {
                "opportunity": updated,
                "deployment": {
                    "rate_card_id": f"RC-NXT-{int(datetime.utcnow().timestamp()) % 100000}",
                    "index_pegged": payload.index_pegging_code or "ICIS-POLYMER-INDEX",
                    "rules": payload.rate_card_rules or "Quarterly retrospective true-ups enabled",
                    "deployed_at": datetime.utcnow().isoformat()
                }
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
