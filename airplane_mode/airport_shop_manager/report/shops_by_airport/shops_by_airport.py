# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt
import frappe
from frappe.query_builder.functions import Sum, Count


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data)

	return columns, data, None, chart


def get_columns():
	columns = [
		{
			"fieldname": "airport",
			"label": "Airport",
			"fieldtype": "Link",
			"options": "Airport",
			"width": 150
		},

		{
			"fieldname": "total_shop",
			"label": "Total shops",
			"fieldtype": "Int",
			"width": 120
		},
		{
			"fieldname": "total_rental",
			"label": "Total rental",
			"fieldtype": "Currency",
			"width": 120
		}
	]
	return columns


def get_data(filters):
	airport = frappe.qb.DocType('Airport')
	shop = frappe.qb.DocType('Shop')
	shop_contract = frappe.qb.DocType('Shop Contract')

	query = (frappe.qb.from_(airport)
			 .select(
					 airport.name.as_("airport"),
					 airport.code.as_("code"),
					 Count(shop.name).as_("total_shop"),
					 Sum(shop.rent_amount).as_("total_rental")
					 )
			 .left_join(shop)
			 .on(shop.airport == airport.name)
			 .left_join(shop_contract)
			 .on(shop.name == shop_contract.physical_shop)
			 .groupby(airport.name)
			 .where(shop.available_for_lease != 1)
			 )
	result = query.run(as_dict=True)
	return result


def get_chart_data(data):
	labels = []
	values = []

	for row in data:
		labels.append(row.code)
		values.append(row.total_shop)

	chart = {
		"data": {
			"labels": labels,
			"datasets": [
				{
					"name": "Shops overview",
					"values": values
				}
			]
		},
		"type": "donut",
		"colors": ["#7cd6fd", "#743ee2", "#5e64ff", "#ff5858", "#ffa00a"]
	}

	return chart
