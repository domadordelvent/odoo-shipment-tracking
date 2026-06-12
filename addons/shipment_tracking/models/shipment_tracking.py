import requests
import logging
from odoo import models, fields, api

_logger = logging.getLogger(__name__)

class ShipmentTracking(models.Model):
    _name = "shipment.tracking"
    _description = "Shipment Tracking"

    name = fields.Char(
        string="Reference",
        required=True,
        default="New",
    )

    tracking_number = fields.Char(
        string="Tracking Number",
        required=True,
    )

    carrier = fields.Selection(
        [
            ("dhl", "DHL"),
            ("ups", "UPS"),
            ("fedex", "FedEx"),
            ("correos", "Correos"),
        ],
        string="Carrier",
        required=True,
        default="dhl",
    )

    current_status = fields.Char(
        string="Current Status",
        readonly=True,
    )

    estimated_delivery = fields.Date(
        string="Estimated Delivery",
        readonly=True,
    )

    last_update = fields.Datetime(
        string="Last Update",
        readonly=True,
    )

    event_ids = fields.One2many(
        "shipment.tracking.event",
        "tracking_id",
        string="Tracking Events",
    )

    has_new_update = fields.Boolean(
    string="New Update",
    default=False,
    readonly=True,
    )

    update_icon = fields.Char(
        string="",
        compute="_compute_update_icon",
    )

    def _compute_update_icon(self):
        for record in self:
            record.update_icon = "🔔" if record.has_new_update else ""

    @api.model
    def cron_check_shipment_status(self):
        shipments = self.search([
            ("tracking_number", "!=", False),
            ("current_status", "not in", ["delivered", "failed"])
        ])

        _logger.info("Checking %s shipments via cron", len(shipments))

        for shipment in shipments:
            try:
                shipment.action_check_status()
            except Exception as e:
                _logger.exception(
                    "Error checking shipment %s: %s",
                    shipment.tracking_number,
                    e
                )

    def action_check_status(self):
        for record in self:
            old_status = record.current_status

            url = f"http://fastapi:8000/tracking/{record.tracking_number}"
            response = requests.get(url, timeout=10)
            data = response.json()

            new_status = data.get("status")

            if old_status and old_status != new_status:
                record.has_new_update = True

            record.current_status = new_status
            record.estimated_delivery = data.get("estimated_delivery")
            record.last_update = fields.Datetime.now()

            for event in data.get("history", []):
                existing_event = self.env["shipment.tracking.event"].search([
                    ("tracking_id", "=", record.id),
                    ("event_date", "=", event.get("date")),
                    ("status", "=", event.get("status")),
                ], limit=1)

                if not existing_event:
                    self.env["shipment.tracking.event"].create({
                        "tracking_id": record.id,
                        "event_date": event.get("date"),
                        "status": event.get("status"),
                        "location": event.get("location"),
                        "description": event.get("description"),
                    })

    def action_mark_as_read(self):
        for record in self:
            record.has_new_update = False


class ShipmentTrackingEvent(models.Model):
    _name = "shipment.tracking.event"
    _description = "Shipment Tracking Event"
    _order = "event_date desc"

    tracking_id = fields.Many2one(
        "shipment.tracking",
        string="Shipment",
        required=True,
        ondelete="cascade",
    )

    event_date = fields.Datetime(
        string="Event Date",
        required=True,
    )

    status = fields.Char(
        string="Status",
        required=True,
    )

    location = fields.Char(
        string="Location",
    )

    description = fields.Text(
        string="Description",
    )
