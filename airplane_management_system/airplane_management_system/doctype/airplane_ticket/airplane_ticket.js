// Copyright (c) 2026, kartik  and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Airplane Ticket", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Airplane Ticket', {
    refresh(frm) {
        // Add a custom button for seat assignment
        frm.add_custom_button(__('Assign Seat'), function() {
            // Show a dialog box
            let dialog = new frappe.ui.Dialog({
                title: __('Assign Seat'),
                fields: [
                    {
                        fieldtype: 'Data',
                        fieldname: 'seat_number',
                        label: __('Seat Number'),
                        reqd: 1,  // Required field
                        description: __('Enter the seat number (e.g., 12A, 5C)')
                    }
                ],
                primary_action: function() {
                    // Get the value from the input field
                    let seat_value = dialog.get_value('seat_number');
                    
                    // Set it to the Seat field in the form
                    frm.set_value('seat', seat_value);
                    
                    // Close the dialog
                    dialog.hide();
                }
            });
            
            // Show the dialog
            dialog.show();
        });
    }
});