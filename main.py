from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uuid
from datetime import datetime
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
executions: Dict[str, "ExecutionStatus"] = {}

# Pydantic models
class PDFProcessRequest(BaseModel):
    file_id: str

class ExecutionStatus(BaseModel):
    execution_id: str
    status: str
    started_at: str
    completed_at: Optional[str] = None
    error: Optional[str] = None

class ExecuteResponse(BaseModel):
    execution_id: str
    status: str

# Directories
UPLOADS_DIR = Path("./uploads")
OUTPUTS_DIR = Path("./outputs")
UPLOADS_DIR.mkdir(exist_ok=True)
OUTPUTS_DIR.mkdir(exist_ok=True)


async def process_pdf_background(execution_id: str, file_id: str):
    """Background task for PDF processing"""
    pass


@app.get("/")
async def root():
    return {"service": "ETL Anything API",
            "status": "running",
            "version": "1.0.0"}


@app.post("/api/process", response_model=ExecuteResponse)
async def process_pdf(
    request: PDFProcessRequest,
    background_tasks: BackgroundTasks
):
    """Execute PDF processing in background"""
    pass


@app.get("/api/status/{execution_id}")
async def get_status(execution_id: str):
    """Get execution status"""
    pass


@app.get("/api/download/{execution_id}")
async def download_output(execution_id: str):
    """Download processed output"""
    pass