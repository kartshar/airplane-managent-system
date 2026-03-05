import frappe

@frappe.whitelist()
def update_airport_shop(name):
    
    # Get JSON body data
    data = frappe.request.get_json()

    # Check if document exists
    if not frappe.db.exists("Airport Shop", name):
        return {
            "error": "Shop not found"
        }

    # Fetch existing document
    shop = frappe.get_doc("Airport Shop", name)

    # Update fields only if provided
    shop.airport = data.get("airport", shop.airport)
    shop.shop_number = data.get("shop_number", shop.shop_number)
    shop.shop_name = data.get("shop_name", shop.shop_name)
    shop.area = data.get("area", shop.area)
    shop.status = data.get("status", shop.status)
    shop.rent_amount = data.get("rent_amount", shop.rent_amount)

    # Save document
    shop.save()
    frappe.db.commit()

    return {
        "message": "Shop Updated Successfully",
        "name": shop.name
    }