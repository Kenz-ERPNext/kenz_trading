import frappe


@frappe.whitelist()
@frappe.validate_and_sanitize_search_inputs
def item_uom_query(doctype, txt, searchfield, start, page_len, filters):
	"""UOM link search for item child tables: only the selected item's stock UOM
	and the UOMs in its "UOMs" (conversion) table.

	Unlike ERPNext's get_item_uom_query, this does not depend on the
	Stock Settings flag "Allow UOM with Conversion Rate Defined in Item".
	"""
	item_code = (filters or {}).get("item_code")
	if not item_code or not frappe.get_list("Item", filters={"name": item_code}, pluck="name"):
		return []

	stock_uom = frappe.db.get_value("Item", item_code, "stock_uom")
	rows = frappe.get_all(
		"UOM Conversion Detail",
		filters={"parent": item_code, "parenttype": "Item", "parentfield": "uoms"},
		fields=["uom", "conversion_factor"],
		order_by="idx",
		as_list=1,
	)

	result = []
	seen = set()
	if stock_uom:
		result.append((stock_uom, 1))
		seen.add(stock_uom)
	for uom, factor in rows:
		if uom and uom not in seen:
			result.append((uom, factor))
			seen.add(uom)

	txt = (txt or "").lower()
	if txt:
		result = [r for r in result if txt in r[0].lower()]

	start, page_len = int(start or 0), int(page_len or 20)
	return result[start : start + page_len]
