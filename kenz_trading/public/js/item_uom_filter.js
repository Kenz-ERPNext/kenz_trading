// In every form, limit the "UOM" field of item child tables (Sales/Purchase Invoice,
// Quotation, Sales/Purchase Order, Delivery Note, Stock Entry, Material Request, ...)
// to the selected item's stock UOM and the UOMs set in its UOM conversion table.
// Applied on form-refresh so it runs after ERPNext's own set_query calls.
(function () {
	const QUERY = "kenz_trading.api.uom.item_uom_query";

	function apply_item_uom_filter(frm) {
		if (!frm || !frm.meta) return;

		(frm.meta.fields || []).forEach((df) => {
			if (df.fieldtype !== "Table" || !df.options) return;

			const child_meta = frappe.get_meta(df.options);
			if (!child_meta) return;

			const has_item = child_meta.fields.some((f) => f.fieldname === "item_code");
			const uom_df = child_meta.fields.find(
				(f) => f.fieldname === "uom" && f.fieldtype === "Link" && f.options === "UOM"
			);
			if (!has_item || !uom_df) return;

			const grid = frm.fields_dict[df.fieldname] && frm.fields_dict[df.fieldname].grid;
			if (!grid || !grid.get_field("uom")) return;

			frm.set_query("uom", df.fieldname, (doc, cdt, cdn) => {
				const row = locals[cdt][cdn] || {};
				return {
					query: QUERY,
					filters: { item_code: row.item_code || "" },
				};
			});
		});
	}

	$(document).on("form-refresh", (e, frm) => apply_item_uom_filter(frm));
})();
