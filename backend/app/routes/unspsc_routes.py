from fastapi import APIRouter, HTTPException, Query
from app.services.ai_service import AIService

router = APIRouter(prefix="/api/unspsc", tags=["UNSPSC Taxonomy"])

@router.get("/search", response_model=dict)
def search_unspsc(
    q: str = Query("", description="Search term or code"),
    limit: int = Query(25, description="Max results")
):
    try:
        results = AIService.search_unspsc(q, limit)
        return {"success": True, "count": len(results), "data": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/dictionary", response_model=dict)
def get_dictionary():
    try:
        dict_data = AIService.load_unspsc_dictionary()
        return {"success": True, "count": len(dict_data), "data": dict_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
