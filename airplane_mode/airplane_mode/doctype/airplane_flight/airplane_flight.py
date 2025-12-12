# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class AirplaneFlight(WebsiteGenerator):
	def before_validate(self):
		self.route = self.name

@frappe.whitelist()
def check_capacity(flight):
	print(flight)
	print("#### check_capacity triggered!")
	flight_doc = frappe.get_doc("Airplane Flight", flight)
	airplane = frappe.get_doc("Airplane", flight_doc.airplane)

	tickets_sold = frappe.db.count("Airplane Ticket", {"flight": flight})

	if tickets_sold >= airplane.capacity:
		return {"disabled": True, "message": "Flight full"}
	return {"disabled": False}
