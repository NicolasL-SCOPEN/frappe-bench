# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FlightPassenger(Document):
	def before_validate(self):
		"""Returns the passenger's full name"""
		full_name = self.first_name + " " + self.last_name
		self.full_name = full_name
		print(f"#######{self.name}")
		#print(self.__dict__)
		#return f"{self.first_name} {self.last_name}"
