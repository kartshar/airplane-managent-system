import frappe
import random
from frappe import _
from frappe.model.document import Document


class AirplaneTicket(Document):
    pass
    # def validate(self):
    #     total=0
    #     for row in self.add_ones:
    #         total=total+row.amount
    #     self.total_amount=self.flight_price or 0 + total or 0


    #     if self.status!='Bordered':
    #         frappe.throw("error on submiiting")
     

    #     numbers=random.randint(1,99)
    #     letters=['A','B','C','D','E']
    #     lett=random.choice(letters)
    #     self.seat=str(numbers)+lett

    #        # Get the selected flight
    #     flight = frappe.get_doc("Airplane Flight", self.flight)

    #     # Get the airplane linked to the flight
    #     airplane = frappe.get_doc("Airplane", flight.airplane)

    #     # Get airplane capacity
    #     capacity = airplane.capacity

    #     # Count existing tickets for this flight
    #     # Ignore cancelled tickets (docstatus = 2)
    #     booked_tickets = frappe.db.count(
    #         "Airplane Ticket",
    #         {
    #             "flight": self.flight,
    #             "docstatus": ["!=", 2]
    #         }
    #     )

    #     # If updating existing ticket, subtract 1
    #     if not self.is_new():
    #         booked_tickets -= 1

    #     # Check capacity
    #     if booked_tickets >= capacity:
    #         frappe.throw(
    #             _("Cannot create ticket. Flight is fully booked. Maximum capacity is {0} seats.").format(capacity)
    #         )