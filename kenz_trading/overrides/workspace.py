"""Business Hub content on the standard "Home" workspace, for Accounts Managers only.

The "Business Hub" workspace (kenz_trading/workspace/business_hub) only holds the
layout: shortcuts, masters, transactions and reports. It never shows in the
sidebar. When a user with a Business Hub role opens "Home", they get the
Business Hub layout and widgets. Everyone else gets the normal ERPNext Home.
"""

import json

import frappe
from frappe.desk.desktop import get_desktop_page as _get_desktop_page
from frappe.desk.doctype.workspace.workspace import save_page as _save_page

# Frappe v16 removed get_workspace_sidebar_items (the sidebar was rebuilt), so a
# hard import here breaks boot_session and with it the whole desk.
try:
	from frappe.desk.desktop import get_workspace_sidebar_items as _get_workspace_sidebar_items
except ImportError:
	_get_workspace_sidebar_items = None

# v16 sends the sidebar pages (with each page's layout) from get_workspaces instead.
try:
	from frappe.desk.desktop import get_workspaces as _get_workspaces
except ImportError:
	_get_workspaces = None

BUSINESS_HUB = "Business Hub"
HOME = "Home"
# Only these roles get the Business Hub content on Home.
# Keep in step with the "roles" table of the Business Hub workspace JSON.
WORKSPACE_ROLES = {"Accounts Manager"}


def uses_business_hub(user=None):
	# Read the roles ticked on the User itself: frappe.get_roles() reports every
	# role for Administrator, so it cannot be used to tell them apart.
	user = user or frappe.session.user
	return bool(
		frappe.db.exists(
			"Has Role",
			{"parenttype": "User", "parent": user, "role": ["in", list(WORKSPACE_ROLES)]},
		)
	)


def _business_hub_content():
	return frappe.db.get_value("Workspace", BUSINESS_HUB, "content")


def _adjust_pages(pages):
	"""Drop Business Hub from the list; for Business Hub users, give Home its layout."""
	pages = [p for p in (pages or []) if p.get("name") != BUSINESS_HUB]
	if uses_business_hub():
		content = _business_hub_content()
		if content:
			for p in pages:
				if p.get("name") == HOME and p.get("public"):
					p["content"] = content
	return pages


@frappe.whitelist()
def get_workspace_sidebar_items():
	if _get_workspace_sidebar_items is None:
		frappe.throw(frappe._("Not available in this Frappe version"), frappe.PermissionError)
	result = _get_workspace_sidebar_items()
	if result:
		result["pages"] = _adjust_pages(result.get("pages"))
	return result


@frappe.whitelist()
def get_desktop_page(page):
	data = json.loads(page) if isinstance(page, str) else (page or {})
	name = data.get("name")
	if name == BUSINESS_HUB and not uses_business_hub():
		frappe.throw(frappe._("Not permitted"), frappe.PermissionError)
	if name == HOME and data.get("public") and uses_business_hub() and frappe.db.exists("Workspace", BUSINESS_HUB):
		page = json.dumps({"name": BUSINESS_HUB, "title": BUSINESS_HUB, "public": 1})
	return _get_desktop_page(page)


@frappe.whitelist()
def save_page(title=None, public=None, new_widgets=None, blocks=None, name=None):
	# Frappe v15 sends the page as `title`, v16 as `name`; frappe's own save_page
	# takes it first either way, so pass it on positionally.
	title = title or name
	# A Business Hub user editing "Home" sees the Business Hub layout; saving it
	# would overwrite ERPNext's Home for everyone else.
	if title == HOME and frappe.parse_json(public) and uses_business_hub():
		frappe.throw(
			frappe._(
				"Home shows the Business Hub layout for Accounts Managers and cannot be edited here. "
				"Change it in the Kenz Trading app."
			)
		)
	return _save_page(title, public, new_widgets, blocks)


@frappe.whitelist()
def get_workspaces():
	if _get_workspaces is None:
		frappe.throw(frappe._("Not available in this Frappe version"), frappe.PermissionError)
	result = _get_workspaces()
	if result:
		result["pages"] = _adjust_pages(result.get("pages"))
	return result


def boot_session(bootinfo):
	# v15
	if bootinfo.get("allowed_workspaces"):
		bootinfo.allowed_workspaces = _adjust_pages(bootinfo.allowed_workspaces)
	# v16
	if (bootinfo.get("workspaces") or {}).get("pages"):
		bootinfo.workspaces["pages"] = _adjust_pages(bootinfo.workspaces["pages"])
	bootinfo.kenz_business_hub = 1 if uses_business_hub() else 0
