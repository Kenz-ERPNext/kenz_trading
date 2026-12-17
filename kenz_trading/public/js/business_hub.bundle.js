// Accounts Managers see the Business Hub layout on "Home"; this class switches on
// its boxed style (public/css/business_hub.bundle.css) for them only.
if (frappe.boot && frappe.boot.kenz_business_hub) {
	document.documentElement.classList.add("kenz-bh");
}
