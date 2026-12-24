app_name = "kenz_trading"
app_title = "Kenz Trading"
app_publisher = "TBO"
app_description = "Trading"
app_email = "info@teambackoffice.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "kenz_trading",
# 		"logo": "/assets/kenz_trading/logo.png",
# 		"title": "Kenz Trading",
# 		"route": "/kenz_trading",
# 		"has_permission": "kenz_trading.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/kenz_trading/css/kenz_trading.css"

# Quick Entry customizations (item_quick_entry.js / party_quick_entry.js) define
# frappe.ui.form.ItemQuickEntryForm / SupplierQuickEntryForm / CustomerQuickEntryForm - global
# slots Frappe checks no matter which page a Quick Entry dialog gets opened from (e.g. a "+" quick-
# add on a Link field in some unrelated doctype's form), so these have to load on every page via
# app_include_js rather than doctype_js, which only loads on that one doctype's own pages. Order
# matters: item_inline_row.js must load before the three editors that use InlineRowForm, and those
# before item_quick_entry.js / item_child_table_price_editor.js which construct them.
app_include_js = [
	"/assets/kenz_trading/js/item_inline_row.js",
	"/assets/kenz_trading/js/item_uom_editor.js",
	"/assets/kenz_trading/js/item_price_editor.js",
	"/assets/kenz_trading/js/item_barcode_editor.js",
	"/assets/kenz_trading/js/item_quick_entry.js",
	"/assets/kenz_trading/js/item_child_table_price_editor.js",
	"/assets/kenz_trading/js/party_quick_entry.js",
]

# include js, css files in header of web template
# web_include_css = "/assets/kenz_trading/css/kenz_trading.css"
# web_include_js = "/assets/kenz_trading/js/kenz_trading.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "kenz_trading/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Sales Invoice" : "public/js/sales_invoice.js",
    "Purchase Invoice" : "public/js/purchase_invoice.js",
    "Purchase Order" : "public/js/purchase_order.js",
    "Item" : "public/js/item.js",
    "Quotation" : "public/js/quotation.js",
    "Customer" :"public/js/customer.js",
    "Item Price" : "public/js/item_price.js",
    "Sales Order" : "public/js/sales_order.js",
    "Payment Entry" : "public/js/payment_entry.js",
    "BOM" : "public/js/bom.js"
}

doctype_css = {
    "Sales Invoice": "public/css/sales_invoice.css",
    "Sales Order": "public/css/sales_invoice.css",
    "Purchase Invoice": "public/css/sales_invoice.css",
    "Purchase Order": "public/css/sales_invoice.css"
}

 
doctype_list_js = {
    "Sales Invoice": "public/js/sales_invoice_list.js",
    "Purchase Invoice": "public/js/purchase_invoice_list.js",
    "Payment Entry": "public/js/payment_entry_list.js",
    "Stock Entry": "public/js/stock_entry_list.js",
    }
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "kenz_trading/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "kenz_trading.utils.jinja_methods",
# 	"filters": "kenz_trading.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "kenz_trading.install.before_install"
# after_install = "kenz_trading.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "kenz_trading.uninstall.before_uninstall"
# after_uninstall = "kenz_trading.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "kenz_trading.utils.before_app_install"
# after_app_install = "kenz_trading.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "kenz_trading.utils.before_app_uninstall"
# after_app_uninstall = "kenz_trading.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "kenz_trading.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

permission_query_conditions = {
	# "Item": "kenz_trading.events.item.get_permission_query_conditions_for_item",

    "Item": "kenz_trading.events.item.get_permission_query_conditions"

    
} 


has_permission = {
    "Item": "kenz_trading.events.item.item_has_permission"
}

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }


# override_doctype_class = {
#     "Item": "kenz_trading.events.item.CustomItem"
# }
override_doctype_class = {
    "BOM Item": "kenz_trading.overrides.bom_item.CustomBOMItem",
}
# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	#   "Customer":{
    #      "before_insert":"kenz_trading.events.customer.customer_auto_name"
    # },

    "Supplier": {
        "validate": "kenz_trading.events.quick_entry.stash_quick_entry_fields",
    },
    "Customer": {
        "validate": "kenz_trading.events.quick_entry.stash_quick_entry_fields",
    },
    "Address": {
        "before_insert": "kenz_trading.events.quick_entry.apply_quick_entry_fields",
    },
    "Contact": {
        "before_insert": "kenz_trading.events.quick_entry.apply_quick_entry_fields",
    },
    "Item": {
        "on_update": "kenz_trading.events.item.sync_price_list_rates",
    },

    "Warehouse":{
        "validate":"kenz_trading.events.warehouse.validate_warehouse"
    },

    "Sales Invoice":{
        "before_validate": "kenz_trading.events.sales_invoice.apply_payment_mode_rules",
        "on_submit": [
            "kenz_trading.events.sales_invoice.on_submits",
            "kenz_trading.events.sales_invoice.create_payment_entry_for_cash"
        ],
        "validate": [
            "kenz_trading.events.sales_invoice.validate_item_branch",
            "kenz_trading.events.sales_invoice.force_uncheck_update_outstanding_for_self",
            "kenz_trading.events.sales_invoice.set_return_additional_references",
        ],
        "has_permission": "kenz_trading.events.item.item_has_permission"

    },

    "Purchase Invoice":{
        "validate": "kenz_trading.events.purchase_invoice.force_uncheck_update_outstanding_for_self",
    },

}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"kenz_trading.tasks.all"
# 	],
# 	"daily": [
# 		"kenz_trading.tasks.daily"
# 	],
# 	"hourly": [
# 		"kenz_trading.tasks.hourly"
# 	],
# 	"weekly": [
# 		"kenz_trading.tasks.weekly"
# 	],
# 	"monthly": [
# 		"kenz_trading.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "kenz_trading.install.before_tests"

# Overriding Methods
# ------------------------------

# override_whitelisted_methods = {
#     "erpnext.controllers.queries.item_query": "kenz_trading.events.sales_invoice.custom_item_query"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "kenz_trading.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
before_request = ["kenz_trading.patches.monkey_patches.apply"]
# after_request = ["kenz_trading.utils.after_request"]

# Job Events
# ----------
# before_job = ["kenz_trading.utils.before_job"]
# after_job = ["kenz_trading.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"kenz_trading.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# fixtures = [
#     {"dt":"Property Setter","filters":[["module","in",["Kenz Trading"]]]},
#     {"dt":"Custom Field","filters":[["module","in",["Kenz Trading"]]]},
#     # {"dt":"Web Form","filters":[["module","in",["Kenz Trading"]]]},


# ]


after_migrate = [
    "kenz_trading.patches.field_order.execute",
    "kenz_trading.patches.remove_broken_additional_ids_field.execute"
]


fixtures = [
   
    {
        "doctype": "Custom Field",
        "filters": [
            [
                "name",
                "in",

                
                [
                "Sales Invoice Item-custom_remark",
                "Sales Invoice-custom_sub_details",
                "Sales Invoice-custom_core",
                "Sales Invoice-custom_test",
                "Sales Invoice-custom_a",
                "Sales Invoice-custom_b",
                "Sales Invoice-custom_total",
                "Sales Invoice-custom_total_test",
                "Sales Invoice-custom_c",

                "Sales Order-custom_new",
                "Sales Order-custom_test",
                "Sales Order-custom_a",
                "Sales Order-custom_sub_details",
                "Sales Order-custom_total",

                "Purchase Invoice-custom_new",
                "Purchase Invoice-custom_a",
                "Purchase Invoice-custom_b",
                "Purchase Invoice-custom_sub_details",
                "Purchase Invoice-custom_totals_kenz",

                "Company-custom_cr_no",
                "Customer-custom_cr_no",

                "Sales Invoice-custom_additional_information",
                "Sales Invoice-custom_attention",
                "Sales Invoice-custom_due_date",
                "Sales Invoice-custom_a1",
                "Sales Invoice-custom_payment_term",
                "Sales Invoice-custom_location",
                "Sales Invoice-custom_delivery_note_no",
                "Sales Invoice-custom_notes"
                "Sales Invoice-custom_note",
                "Sales Invoice-custom_bank_details",
                "Sales Invoice-custom_po_no",
                "Quotation-custom_po_no",
                "Sales Invoice-custom_five_transaction",
                "Sales Invoice-custom_last_five_transaction_details",
                "Sales Invoice-custom_section_break_kzlxf"
                "Sales Invoice-custom_stock_details"
       
                "Item-custom_minimum_sale_price",
                "Item-custom_maximum_sale_price",
                "Sales Order-custom_attention",
                "Sales Order-custom_subject",
                # "Item-custom_branch",
                "Sales Invoice-custom_mode_of_payment",
                "Sales Invoice-custom_cheque_number",
                "Sales Invoice-custom_cheque_date",
                "Customer-custom_branch",
                "Supplier-custom_branch",
                "Sales Order-custom_branch",
                "Purchase Order-custom_branch",
                "Mode of Payment-custom_branch",
                "Item-custom_branch_list",
                "Item-custom_rack_number",
                "Sales Invoice Item-custom_rack_number",
                "Sales Order-custom_last_five",
                "Sales Order-custom_last_five_transaction_details",
                "Sales Order-custom_session_user",
                "Sales Invoice-custom_payment_mode",
                "BOM Item-custom_available_qty"
                




                ]]
        ] 
    },

    {"doctype":"Property Setter",
				"filters": [
					["name", "in",[

                    "Sales Invoice-items_section-collapsible",
                   

                    "Sales Order-sec_warehouse-collapsible",
                    "Sales Order-main-field_order",

                    "Purchase Invoice-sec_warehouse-collapsible",
         
                    "Item-custom_branch_list-ignore_user_permissions",
                    "Customer-custom_cr_no-allow_in_quick_entry",
                    "Customer-custom_vat_registration_number-allow_in_quick_entry",
                    "Purchase Invoice-update_stock-default",
                    "Sales Invoice-update_stock-default",

                    "Purchase Invoice-main-field_order",
                    "Sales Invoice-main-field_order",
                    "Sales Invoice Item-main-field_order",
                    "Sales Invoice-is_pos-default",
                    "BOM Item-item_code-columns"

                ]]

        ]
    },
]
