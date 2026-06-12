# Odoo Shipment Tracking

Track shipments directly from Odoo using a FastAPI backend with automatic synchronization.

---

## Features

- 📦 Shipment management in Odoo 18
- 🚚 Multiple carriers (DHL, UPS, FedEx, Correos)
- 🔄 Manual tracking update using **Check Status**
- ⏰ Automatic synchronization using **Odoo Cron**
- 📜 Complete tracking history
- 🔔 Visual indicator for new tracking updates
- 🔒 Read-only synchronized tracking events
- 🌐 REST API integration with FastAPI
- 🐳 Docker development environment

---

## Architecture

```text
                    Driver App / External System
                               │
                               ▼
                         FastAPI REST API
                               │
                GET /tracking/{tracking_number}
                               │
                               ▼
                         Odoo Shipment Module
                     │                    │
             Check Status          Automatic Cron
                     │                    │
                     └──────────┬─────────┘
                                ▼
                     Shipment Tracking History
```

---

## Manual vs Automatic Updates

### Check Status

Updates **only the currently opened shipment**.

Ideal when the user wants to refresh a specific shipment immediately.

---

### Automatic Cron

Runs periodically in the background and updates **all active shipments** automatically.

Both methods execute the same business logic, ensuring identical results.

---

## Technologies

- Odoo 18
- Python
- FastAPI
- REST API
- Docker
- PostgreSQL

---

## Screenshots

### Menu

![Menu](screenshots/menu.png)

---

### Shipment list

![List](screenshots/list.png)

---

### Status

![Status](screenshots/check_status.png)

---

### FastAPI Swagger

![Swagger](screenshots/FastAPI_get.png)

---

### New Tracking Update

![New Update](screenshots/FastAPI_post.png)

---

## Video

 https://youtu.be/xDZn1tMBH2Q 

---

## Project Structure

```
odoo-shipment-tracking/
│
├── fastapi/
│   ├── main.py
│   └── requirements.txt
│
├── odoo_shipment_tracking/
│   ├── models/
│   ├── views/
│   ├── security/
│   ├── data/
│   └── __manifest__.py
│
└── docker-compose.yml
```

---

## REST API

### Update shipment

```
POST /driver/update-location
```

Example

```json
{
    "tracking_number": "DHL002",
    "carrier": "DHL",
    "status": "Out for Delivery",
    "location": "Barcelona",
    "latitude": 41.3874,
    "longitude": 2.1686,
    "description": "Package is out for delivery"
}
```

---

### Get shipment status

```
GET /tracking/{tracking_number}
```

---

## Design Decisions

- FastAPI acts as the source of truth.
- Odoo synchronizes shipment information from FastAPI.
- Tracking history is read-only inside Odoo.
- Manual and automatic updates share the same business logic.

---

## Future Improvements

- GPS integration using Traccar
- Interactive map
- Email notifications
- Webhooks
- Driver mobile application

---

## Author

Jordi Prim

GitHub

https://github.com/domadordelvent