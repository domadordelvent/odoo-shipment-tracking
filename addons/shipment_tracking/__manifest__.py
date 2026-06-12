{
    "name": "Shipment Tracking",
    "version": "18.0.1.0.0",
    "summary": "Shipment tracking integration with FastAPI",
    "author": "Jordi Prim",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/shipment_tracking_views.xml",
        "views/shipment_tracking_menus.xml",
        "data/ir_cron.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
