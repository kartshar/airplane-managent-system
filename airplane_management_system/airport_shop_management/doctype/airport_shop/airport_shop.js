// Copyright (c) 2026, kartik  and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airport Shop", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Shop', {
    onload: function(frm) {
        frm.set_query("shop_type", function() {
            return {
                filters: {
                    enabled: 1
                }
            };
        });
    }
});