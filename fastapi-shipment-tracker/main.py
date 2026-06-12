from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Shipment Tracking API")

tracking_data = {}


class DriverUpdate(BaseModel):
    tracking_number: str
    carrier: str = "DHL"
    status: str
    location: str
    latitude: float | None = None
    longitude: float | None = None
    description: str | None = None


@app.get("/")
def root():
    return {"message": "Shipment Tracking API is running"}


@app.post("/driver/update-location")
def update_driver_location(update: DriverUpdate):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    event = {
        "date": now,
        "status": update.status,
        "location": update.location,
        "latitude": update.latitude,
        "longitude": update.longitude,
        "description": update.description or "Driver location updated",
    }

    if update.tracking_number not in tracking_data:
        tracking_data[update.tracking_number] = {
            "tracking_number": update.tracking_number,
            "carrier": update.carrier,
            "status": update.status,
            "estimated_delivery": "2026-06-15",
            "history": [],
        }

    tracking_data[update.tracking_number]["status"] = update.status
    tracking_data[update.tracking_number]["carrier"] = update.carrier
    tracking_data[update.tracking_number]["history"].append(event)

    return {
        "message": "Tracking updated successfully",
        "tracking_number": update.tracking_number,
        "event": event,
    }


@app.get("/tracking/{tracking_number}")
def get_tracking(tracking_number: str):
    if tracking_number not in tracking_data:
        return {
            "tracking_number": tracking_number,
            "carrier": "DHL",
            "status": "No updates yet",
            "estimated_delivery": None,
            "history": [],
        }

    return tracking_data[tracking_number]