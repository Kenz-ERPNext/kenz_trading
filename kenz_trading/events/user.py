import frappe

DEFAULT_WORKSPACE = "Business Hub"


def set_default_workspace(doc, method=None):
	"""New users open the Business Hub workspace after login."""
	if not doc.default_workspace and frappe.db.exists("Workspace", DEFAULT_WORKSPACE):
		doc.default_workspace = DEFAULT_WORKSPACE
