import frappe

WORKSPACE = "Business Hub"
OLD_NAMES = ["Trading"]  # earlier name of this workspace


def execute():
	"""Open the Business Hub workspace after login for every active desk user
	that has no default workspace of their own (or still has its old name)."""
	if not frappe.db.exists("Workspace", WORKSPACE):
		frappe.reload_doc("kenz_trading", "workspace", "business_hub")

	users = frappe.get_all(
		"User",
		filters={"user_type": "System User", "enabled": 1},
		fields=["name", "default_workspace"],
	)
	for user in users:
		if not user.default_workspace or user.default_workspace in OLD_NAMES:
			frappe.db.set_value("User", user.name, "default_workspace", WORKSPACE, update_modified=False)

	for old in OLD_NAMES:
		if frappe.db.get_value("Workspace", old, "module") == "Kenz Trading":
			frappe.delete_doc("Workspace", old, force=True, ignore_permissions=True)

	frappe.clear_cache()
