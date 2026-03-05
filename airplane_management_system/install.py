import frappe
from frappe.custom.doctype.custom_field.custom_field import (
    create_custom_fields as _create_custom_fields,
)

CUSTOM_FIELDS = {
"Item": [
        {
            "fieldname": "warrenty",
            "fieldtype": "Data",
            "label": "Warrenty",
            "insert_after": "item_name",
        },
    ],


}

PROPERTY_SETTERS = [

]

def create_custom_fields():
    _create_custom_fields(CUSTOM_FIELDS, ignore_validate=True)

def make_property_setters():
    for property_setters in PROPERTY_SETTERS:
        frappe.make_property_setter(property_setter, validate_fields_for_doctype=false)
