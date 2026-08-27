import sys
import io
from pathlib import Path
import uvicorn

# Reconfigure stdout for UTF-8 on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

backend_dir = Path(__file__).resolve().parent
if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))

from app.config import PORT, HOST
from app.main import app

if __name__ == "__main__":
    print("=" * 60)
    print(f"[PROCUCEV] Python (FastAPI) Backend Server running on http://localhost:{PORT}")
    print(f"[PROCUCEV] Swagger UI Docs: http://localhost:{PORT}/docs")
    print(f"[PROCUCEV] Health Check: http://localhost:{PORT}/api/health")
    print("=" * 60)

    uvicorn.run(
        app,
        host=HOST,
        port=PORT
    )
