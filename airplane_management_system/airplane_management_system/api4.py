import frappe

@frappe.whitelist(allow_guest=True)
def delete_airport_shop():

    # Allow only DELETE method
    if frappe.request.method != "DELETE":
        frappe.throw("Only DELETE method allowed")

    data = frappe.request.get_json()

    if not data or not data.get("name"):
        frappe.throw("Shop name is required")

    # Check if document exists
    if not frappe.db.exists("Airport Shop", data.get("name")):
        frappe.throw("Shop not found")

    # Delete document
    frappe.delete_doc("Airport Shop", data.get("name"), ignore_permissions=True)
    frappe.db.commit()

    return {
        "message": "Shop Deleted Successfully",
        "name": data.get("name")
    }