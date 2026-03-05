import frappe

@frappe.whitelist(allow_guest=True)
def create_airport_shop():
    
    # Get JSON data sent from Postman / Bruno
    data = frappe.request.get_json()

    # Create document
    shop = frappe.get_doc({
        "doctype": "Airport Shop",
        "airport": data.get("airport"),
        "shop_number": data.get("shop_number"),
        "shop_name": data.get("shop_name"),
        "area": data.get("area"),
        "status": data.get("status"),
        "rent_amount": data.get("rent_amount")
    })

    shop.insert(ignore_permissions=True)
    frappe.db.commit()

    return {
        "message": "Shop Created Successfully",
        "name": shop.name
    }