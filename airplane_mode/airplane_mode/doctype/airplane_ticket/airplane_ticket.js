// Copyright (c) 2025, NL and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
		frm.add_custom_button(__('Assign seat'), function () {
			//frappe.msgprint(frm.doc.name);
			let d = new frappe.ui.Dialog({
				title: 'Select seat',
				fields: [
					{
						label: 'Seat number',
						fieldname: 'seat',
						fieldtype: 'Data'
					},

				],
				primary_action_label: 'Assign',
				primary_action: (values) => {
					console.log(values);
					//frm.doc.seat = values
					frm.set_value('seat', values.seat)
					d.hide();
				}
			});
			d.show();
		}, __('Actions'));
	},

	flight_price(frm, cdt, cdn) {
		console.log(Object.hasOwn(frm.doc, 'flight_price'))
		console.log(frm.doc.flight_price !== 0)
		if (frm.doc.flight_price != null && frm.doc.flight_price !== 0) {
			console.log("ok");
			calculateTotalAmount(frm, cdt, cdn)
		} else {
			console.log("ko");
			frm.set_value('total_amount', 0).then(() => {
				frappe.throw(__('Flight price cannot be null or zero'))
			})
		}
	},
});

frappe.ui.form.on('Airplane Ticket Add-on Item', {
	amount(frm, cdt, cdn) {
		calculateTotalAmount(frm, cdt, cdn)
	},
})

function calculateTotalAmount(frm, cdt, cdn) {
	let row = frappe.get_doc(cdt, cdn);
	console.log("row : ", row)
	console.log("frm : ", frm)
	let totalAmount = 0;
	$.each(frm.doc.add_ons, function (i, d) {
		console.log(i, d)
		totalAmount += d.amount
	})
	totalAmount += frm.doc.flight_price;
	frm.set_value('total_amount', totalAmount)
	/*.then(() => {
		// do something after value is set
	})*/
}

