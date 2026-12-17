import frappe

OLD_DEFAULTS = ["Business Hub", "Trading"]


def execute():
	"""Business Hub content now shows on the standard "Home" workspace for
	Accounts Managers (see kenz_trading.overrides.workspace), so no user needs
	Business Hub as a separate home page. Clear it, and remove the old "Trading"
	workspace from an earlier version."""
	if not frappe.db.exists("Workspace", "Business Hub"):
		frappe.reload_doc("kenz_trading", "workspace", "business_hub")

	for user in frappe.get_all("User", filters={"default_workspace": ["in", OLD_DEFAULTS]}, pluck="name"):
		frappe.db.set_value("User", user, "default_workspace", None, update_modified=False)

	if frappe.db.get_value("Workspace", "Trading", "module") == "Kenz Trading":
		frappe.delete_doc("Workspace", "Trading", force=True, ignore_permissions=True)

	frappe.clear_cache()
