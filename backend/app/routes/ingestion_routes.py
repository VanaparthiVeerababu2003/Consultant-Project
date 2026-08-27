from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
from app.services.db_service import db_service
from app.services.etl_service import ETLService

router = APIRouter(prefix="/api/ingestion", tags=["Ingestion"])

@router.get("/queue", response_model=dict)
def get_ingestion_queue():
    try:
        queue = db_service.get_ingestion_queue()
        return {"success": True, "data": queue}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/category-breakdowns", response_model=dict)
def get_category_breakdowns():
    try:
        details = db_service.get_category_year_details()
        return {"success": True, "data": [d.model_dump() if hasattr(d, 'model_dump') else d for d in details]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/vendor-breakdowns", response_model=dict)
def get_vendor_breakdowns():
    try:
        details = db_service.get_vendor_year_details()
        return {"success": True, "data": [d.model_dump() if hasattr(d, 'model_dump') else d for d in details]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload", response_model=dict)
async def upload_document(
    file: UploadFile = File(...),
    tenant_id: Optional[str] = Form(None)
):
    try:
        contents = await file.read()
        target_tenant = tenant_id or db_service.get_tenant().tenant_id

        result = ETLService.process_file_bytes(
            file_bytes=contents,
            file_name=file.filename,
            file_size=len(contents),
            tenant_id=target_tenant
        )

        # Update tenant evaluated spend
        db_service.update_tenant({
            "total_spend_evaluated_inr": result["total_spend_inr_cr"],
            "total_spend_evaluated": round((result["total_spend_inr_cr"] * 10000000) / 83.8, 2)
        })

        return {
            "success": True,
            "message": f'File "{file.filename}" processed successfully with Pandas ETL',
            "data": {
                "doc": result["doc"],
                "records_count": result["records_count"],
                "total_spend_inr_cr": result["total_spend_inr_cr"],
                "detected_currencies": result.get("detected_currencies", ["USD", "EUR", "GBP", "INR", "AED"]),
                "sample_validation_records": result["sample_validation_records"],
                "category_year_details": result.get("category_year_details", []),
                "vendor_year_details": result.get("vendor_year_details", []),
                "categories": result.get("categories", []),
                "line_items": result.get("line_items", [])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{doc_id}", response_model=dict)
def delete_document(doc_id: str):
    try:
        deleted = db_service.delete_ingestion_doc(doc_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Document not found")
        return {"success": True, "message": f"Document {doc_id} deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
