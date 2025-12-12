# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt
from random import randrange
import random
import string

# import frappe
from frappe.model.document import Document

from frappe import frappe


class AirplaneTicket(Document):
	pass
	# def before_validate(self):
	# 	"""Generate seat number"""
	# 	seat = str(randrange(1, 101, 2)) + random.choice(string.ascii_letters).upper()
	# 	self.seat = seat


