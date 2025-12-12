# Copyright (c) 2025, NL and contributors
# For license information, please see license.txt

import frappe
from frappe.query_builder.functions import Sum


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	chart = get_chart_data(data)

	return columns, data, None, chart


def get_columns():
	columns = [
		{
			"fieldname": "airlines",
			"label": "Airlines",
			"fieldtype": "Link",
			"options": "Airline",
			"width": 150
		},
		{
			"fieldname": "total_revenue",
			"label": "Total revenue",
			"fieldtype": "Currency",
			"width": 120
		}
	]
	return columns


def get_data(filters):
	airline = frappe.qb.DocType('Airline')
	airplane_ticket = frappe.qb.DocType('Airplane Ticket')
	airplane = frappe.qb.DocType('Airplane')
	airplane_flight = frappe.qb.DocType('Airplane Flight')

	query = (frappe.qb.from_(airline)
			 .select(airline.name.as_("airlines"),
					 Sum(airplane_ticket.total_amount).as_("total_revenue"))
			 .left_join(airplane)
			 .on(airplane.airline == airline.name)
			 .inner_join(airplane_flight)
			 .on(airplane_flight.airplane == airplane.name)
			 .inner_join(airplane_ticket)
			 .on(airplane_ticket.flight == airplane_flight.name)
			 .groupby(airline.name)
			 )
	result = query.run(as_dict=True)
	return result


def get_chart_data(data):
	labels = []
	values = []

	for row in data:
		labels.append(row.airlines)
		values.append(row.total_revenue)

	chart = {
		"data": {
			"labels": labels,
			"datasets": [
				{
					"name": "Total Revenue",
					"values": values
				}
			]
		},
		"type": "donut",
		"colors": ["#7cd6fd", "#743ee2", "#5e64ff", "#ff5858", "#ffa00a"]
	}

	return chart
