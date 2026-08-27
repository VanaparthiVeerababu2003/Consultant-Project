import time
from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.config import PORT

# Routers
from app.routes.tenant_routes import router as tenant_router
from app.routes.ingestion_routes import router as ingestion_router
from app.routes.validation_routes import router as validation_router
from app.routes.categorization_routes import router as categorization_router
from app.routes.analytics_routes import router as analytics_router
from app.routes.savings_routes import router as savings_router
from app.routes.conversion_routes import router as conversion_router
from app.routes.unspsc_routes import router as unspsc_router
from app.routes.report_routes import router as report_router
from app.routes.schema_routes import router as schema_router

app = FastAPI(
    title="PROCUCEV AI Procurement Advisory Engine Backend",
    description="Enterprise-grade Python FastAPI backend powering the PROCUCEV ETL pipeline, UNSPSC taxonomy classification, and real-time savings engine.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Logging Middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration_ms = round((time.time() - start) * 1000, 2)
    print(f"[{datetime.utcnow().isoformat()}] {request.method} {request.url.path} - {response.status_code} ({duration_ms}ms)")
    return response

# Health check
@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "platform": "PROCUCEV AI Procurement Advisory Engine Backend (Python FastAPI)",
        "timestamp": datetime.utcnow().isoformat(),
        "port": PORT,
        "docs": "/docs"
    }

# Mount Routers
app.include_router(tenant_router)
app.include_router(ingestion_router)
app.include_router(validation_router)
app.include_router(categorization_router)
app.include_router(analytics_router)
app.include_router(savings_router)
app.include_router(conversion_router)
app.include_router(unspsc_router)
app.include_router(report_router)
app.include_router(schema_router)
