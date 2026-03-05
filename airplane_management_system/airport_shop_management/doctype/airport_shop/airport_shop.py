import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirportShop(WebsiteGenerator):

    def after_save(self):
        self.update_counts()

    def on_trash(self):
        self.update_counts()

    def update_counts(self):
        if not self.airport:
            return

        total = frappe.db.count("Airport Shop", {
            "airport": self.airport
        })

        occupied = frappe.db.count("Airport Shop", {
            "airport": self.airport,
            "status": "Occupied"
        })

        available = total - occupied

        frappe.db.set_value("Airport", self.airport, {
            "total_shops": total,
            "occupied_shops": occupied,
            "available_shops": available
        })