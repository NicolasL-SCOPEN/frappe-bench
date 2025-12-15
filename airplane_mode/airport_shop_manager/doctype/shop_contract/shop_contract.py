# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class ShopContract(WebsiteGenerator):
	def before_validate(self):
		self.route = self.name
