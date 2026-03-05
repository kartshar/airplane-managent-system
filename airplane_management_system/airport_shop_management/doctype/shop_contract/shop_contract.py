# Copyright (c) 2026, kartik  and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


def send_monthly_rent_reminders():

    settings = frappe.get_single("Airport Shop Settings")

    if not settings.enable_rent_reminder:
        return

    contracts = frappe.get_all(
        "Shop Contract",
        filters={"status": "Active"},
        fields=["tenant", "rent_amount"]
    )

    for c in contracts:
        tenant = frappe.get_doc("Shop Tenant", c.tenant)

        if tenant.email:
            frappe.sendmail(
                recipients=tenant.email,
                subject="Monthly Rent Reminder",
                message=f"Your rent of ₹{c.rent_amount} is due."
            )

import frappe
from frappe.model.document import Document


class ShopContract(Document):

    def validate(self):
        settings = frappe.get_single("Airport Shop Settings")

        if not self.rent_amount:
            self.rent_amount = settings.default_rent_amount or 20000

    def on_submit(self):
        if self.shop:
            frappe.db.set_value(
                "Airport Shop",
                self.shop,
                {
                    "status": "Occupied",
                    "tenant": self.tenant,
                    "active_contract": self.name
                }
            )

    def on_cancel(self):
        if self.shop:
            frappe.db.set_value(
                "Airport Shop",
                self.shop,
                {
                    "status": "Available",
                    "tenant": None,
                    "active_contract": None
                }
            )