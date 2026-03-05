import frappe

@frappe.whitelist()
def get_airport_shops():
    """
    Return list of all Airport Shops
    """

    shops = frappe.get_all(
        "Airport Shop",
        fields=[
            "name",
            "airport",
            "shop_number",
            "shop_name",
            "area",
            "status",
            "tenant",
            "rent_amount",
            "route",
            "shop_type"
        ]
    )

    return shops
