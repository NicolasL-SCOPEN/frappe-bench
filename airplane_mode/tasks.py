import frappe

def tenant_payment_reminder():
	contracts = frappe.get_all("Shop Contract", filters={},
							  fields=["name", "tenant", "shop_name"])

	for contract in contracts:
		# frappe.sendmail(
		# 	recipients=["nicolas.lavoine@scopen.fr"],
		# 	subject="Payment reminder for contract {0}".format(contract.name),
		# 	message="Hi {0}, Here is a reminder for the payment of {1}".format(contract.tenant, contract.shop_name)
		# )
		frappe.log_error("############ Reminder sent to {0} for the shop {1}".format(contract.tenant, contract.shop_name))
		print("############ Reminder sent to {0} for the shop {1}".format(contract.tenant, contract.shop_name))

