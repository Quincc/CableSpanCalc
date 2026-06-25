from argparse import ArgumentParser
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from cable_span_calc.web.schemas import CableParameters, CalculationResponse
from cable_span_calc.web.service import calculate

STATIC_DIR = Path(__file__).resolve().parent / "static"


def create_app() -> FastAPI:
    app = FastAPI(
        title="CableSpanCalc Web",
        description="FastAPI interface for cable span load calculations.",
        version="0.1.0",
    )
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.get("/", include_in_schema=False)
    def index():
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/api/health")
    def health():
        return {"status": "ok"}

    @app.get("/api/defaults", response_model=CableParameters)
    def defaults():
        return CableParameters()

    @app.post("/api/calculate", response_model=CalculationResponse)
    def calculate_endpoint(params: CableParameters):
        try:
            return calculate(params)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc

    return app


app = create_app()


def main():
    parser = ArgumentParser(description="Run the CableSpanCalc FastAPI application.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--reload", action="store_true")
    args = parser.parse_args()

    uvicorn.run(
        "cable_span_calc.web.app:create_app",
        factory=True,
        host=args.host,
        port=args.port,
        reload=args.reload,
    )
