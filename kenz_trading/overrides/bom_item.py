import frappe
from erpnext.manufacturing.doctype.bom_item.bom_item import BOMItem
from frappe.utils import flt


class CustomBOMItem(BOMItem):
	# custom_available_qty is a virtual field (see fixtures/custom_field.json). Frappe reads its value
	# from this property. Keep the logic here, not in the field's Options: since Frappe 15.130 an
	# Options expression can no longer query the database, and a failing expression breaks the BOM form.
	@property
	def custom_available_qty(self):
		try:
			return get_available_qty(self.item_code, self.source_warehouse)
		except Exception:
			# never let the stock lookup break loading or editing the BOM
			frappe.logger("kenz_trading").exception("BOM Item Available Qty failed for %s", self.item_code)
			return 0

	@custom_available_qty.setter
	def custom_available_qty(self, value):
		# computed on read; ignore values sent by the browser
		pass


def get_available_qty(item_code, warehouse=None):
	"""Current stock in Stock UOM: in the warehouse and its children, or in all warehouses."""
	if not item_code:
		return 0

	filters = {"item_code": item_code}
	if warehouse:
		filters["warehouse"] = ["descendants of (inclusive)", warehouse]

	return flt(sum(frappe.get_all("Bin", filters=filters, pluck="actual_qty")))
