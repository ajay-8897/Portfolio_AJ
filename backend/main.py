import json
import logging
import re
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="Ajay Rathore Portfolio API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

DATA_FILE = Path(__file__).parent / "data" / "messages.jsonl"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
logger = logging.getLogger(__name__)


class ContactMessage(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=3, max_length=254)
    message: str = Field(min_length=10, max_length=5000)


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/contact", status_code=201)
def submit_contact_message(payload: ContactMessage) -> dict[str, str]:
    name = payload.name.strip()
    email = payload.email.strip()
    message = payload.message.strip()
    if len(name) < 2 or len(message) < 10 or not EMAIL_PATTERN.fullmatch(email):
        raise HTTPException(status_code=422, detail="Please provide a valid name, email, and message.")

    record = {
        "name": name,
        "email": email,
        "message": message,
        "received_at": datetime.now(timezone.utc).isoformat(),
    }

    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with DATA_FILE.open("a", encoding="utf-8") as messages:
            messages.write(json.dumps(record, ensure_ascii=False) + "\n")
    except OSError as error:
        logger.exception("Could not save portfolio contact message")
        raise HTTPException(
            status_code=500,
            detail="Your message could not be saved. Please email Ajay directly.",
        ) from error

    return {"message": "Thanks for reaching out. Your message has been received."}
