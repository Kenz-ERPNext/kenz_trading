// Live "Available Qty" for BOM raw materials.
// custom_available_qty is a virtual field: the server fills it when the BOM loads (see its options
// in fixtures/custom_field.json). This script refreshes it as rows are added or changed.

frappe.ui.form.on("BOM Item", {
	item_code(frm, cdt, cdn) {
		kenz_trading_set_available_qty(cdt, cdn);
	},
	source_warehouse(frm, cdt, cdn) {
		kenz_trading_set_available_qty(cdt, cdn);
	},
});

function kenz_trading_set_available_qty(cdt, cdn) {
	const row = locals[cdt][cdn];
	if (!row.item_code) {
		frappe.model.set_value(cdt, cdn, "custom_available_qty", 0);
		return;
	}
	frappe.call({
		method: "erpnext.stock.utils.get_latest_stock_qty",
		args: { item_code: row.item_code, warehouse: row.source_warehouse || null },
		callback(r) {
			frappe.model.set_value(cdt, cdn, "custom_available_qty", flt(r.message));
		},
	});
}
