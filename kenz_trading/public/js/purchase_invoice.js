// frappe.ui.form.on('Purchase Invoice', {
//     onload(frm) {
//         if (frm.doc.update_stock) {
//             frappe.call({
//                 method: "frappe.client.get_list",
//                 args: {
//                     doctype: "Warehouse",
//                     filters: { "custom_is_default": 1},
//                     fields: ["name"],
//                     limit_page_length: 1
//                 },
//                 callback: function(r) {
//                     if (r.message && r.message.length > 0) {
//                         frm.set_value('set_warehouse', r.message[0].name);
//                         frm.refresh_field('set_warehouse');
//                         frappe.show_alert({
//                             message: 'Warehouse set to: ' + r.message.name,
//                             indicator: 'green'
//                         });
//                     } else {
//                         frappe.msgprint(__('Warehouse "Stores - A" not found.'));
//                     }
//                 }
//             });
//         } else {
//             frm.set_value('set_warehouse', '');
//             frm.refresh_field('set_warehouse');
//         }
//     }
// });




frappe.ui.form.on('Purchase Invoice', {
    onload(frm) {
        if (frm.doc.docstatus !== 0) {
            return;
        }

        if (frm.doc.update_stock) {
            frappe.call({
                method: "frappe.client.get_list",
                args: {
                    doctype: "Warehouse",
                    filters: {
                        custom_is_default: 1
                    },
                    fields: ["name"],
                    limit_page_length: 1
                },
                callback(r) {
                    if (r.message && r.message.length > 0) {
                        frm.set_value(
                            'set_warehouse',
                            r.message[0].name
                        );
                    } else {
                        frappe.msgprint(
                            __('No default warehouse found.')
                        );
                    }
                }
            });
        } else {
            frm.set_value('set_warehouse', '');
        }

       if (frm.doc.is_paid) {
            frm.set_value(
                'paid_amount',
                frm.doc.rounded_total || 0
            );
        }
    }
});


// Live Tax Rate / Tax Amount / Total Amount on item rows (same logic as the
// server-side regional update_itemised_tax_data + fix_inclusive_tax_rounding)
frappe.ui.form.on('Purchase Invoice', {
    refresh(frm) {
        if (frm.cscript._kenz_item_tax_hooked) {
            return;
        }
        const original = frm.cscript._calculate_taxes_and_totals;
        frm.cscript._calculate_taxes_and_totals = function (...args) {
            const result = original.apply(this, args);
            update_item_tax_fields(frm);
            return result;
        };
        frm.cscript._kenz_item_tax_hooked = true;
    }
});

function update_item_tax_fields(frm) {
    if (!frappe.meta.has_field(frm.doc.doctype + ' Item', 'tax_rate')) {
        return;
    }

    const taxes = frm.doc.taxes || [];
    const skip_inclusive_fix = taxes.some(
        (tax) => tax.add_deduct_tax === 'Deduct' || tax.category === 'Valuation'
    );
    const all_inclusive = taxes.length
        && !skip_inclusive_fix
        && taxes.every((tax) => cint(tax.included_in_print_rate));

    (frm.doc.items || []).forEach((row) => {
        const key = row.item_code || row.item_name;
        let tax_rate = 0.0;
        let tax_amount = 0.0;

        taxes.forEach((tax) => {
            if (tax.category === 'Valuation') {
                return;
            }
            let detail = tax.item_wise_tax_detail || {};
            if (typeof detail === 'string') {
                detail = detail ? JSON.parse(detail) : {};
            }
            if (!detail[key]) {
                return;
            }
            const rate = flt(Array.isArray(detail[key]) ? detail[key][0] : detail[key]);
            tax_amount += flt((row.net_amount * rate) / 100, precision('tax_amount', row));
            tax_rate += rate;
        });

        row.tax_rate = flt(tax_rate, precision('tax_rate', row));
        row.tax_amount = flt(tax_amount, precision('tax_amount', row));
        row.total_amount = flt(row.net_amount + row.tax_amount, precision('total_amount', row));

        if (all_inclusive && row.total_amount !== flt(row.amount, precision('total_amount', row))) {
            row.tax_amount = flt(row.amount - row.net_amount, precision('tax_amount', row));
            row.total_amount = flt(row.net_amount + row.tax_amount, precision('total_amount', row));
        }
    });
}


// LAST FIVE TRANSACTION (same as Sales Invoice)
frappe.ui.form.on('Purchase Invoice Item', {
    item_code(frm, cdt, cdn) {
        const row = locals[cdt][cdn];
        if (row.item_code) {
            load_pi_item_transaction_details(row.item_code, frm);
        }
    }
});

function load_pi_item_transaction_details(item_code, frm) {

    frappe.db.get_single_value(
        "Kenza Settings",
        "show_last_5_transaction_in_purchase_invoice"
    ).then(enabled => {

        const field = frm.fields_dict.custom_last_five_transaction_details;
        if (!field) {
            return;
        }

        if (!enabled) {
            field.$wrapper.empty();
            return;
        }

        frappe.call({
            method: 'kenz_trading.events.sales_invoice.get_last_purchase_and_sales',
            args: { item_code: item_code },
            callback: function (r) {

                let purchases = (r.message && r.message.purchases) || [];
                let sales = (r.message && r.message.sales) || [];

                let html = `
                    <style>
                        .pi-last-five .transaction-container {
                            display: flex;
                            gap: 10px;
                            width: 100%;
                        }
                        .pi-last-five .transaction-box {
                            flex: 1;
                            border: 1px solid #dcdcdc;
                            border-radius: 6px;
                            background-color: #f9f9f9;
                            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
                            overflow-y: auto;
                            max-height: 220px;
                            font-size: 12px;
                        }
                        .pi-last-five .transaction-box h4 {
                            background: #e8f5e9;
                            color: #15694f;
                            font-size: 13px;
                            padding: 6px 8px;
                            margin: 0;
                            border-bottom: 1px solid #c5e1a5;
                            text-align: center;
                        }
                        .pi-last-five table.transaction-table {
                            width: 100%;
                            border-collapse: collapse;
                        }
                        .pi-last-five table.transaction-table th,
                        .pi-last-five table.transaction-table td {
                            border: 1px solid #ddd;
                            padding: 4px 6px;
                            text-align: left;
                            white-space: nowrap;
                        }
                        .pi-last-five table.transaction-table th {
                            background-color: #f1f8e9;
                            color: #2e7d32;
                            font-weight: 600;
                        }
                        .pi-last-five td[data-rate] {
                            color: #f02121ff;
                            cursor: pointer;
                            text-align: right;
                        }
                        .pi-last-five td[data-rate]:hover {
                            background: #e3f2fd;
                        }
                    </style>

                    <div class="pi-last-five"><div class="transaction-container">
                        <div class="transaction-box">
                            <h4>Last 5 Purchases</h4>
                            ${get_pi_table_html(purchases, "purchase")}
                        </div>
                        <div class="transaction-box">
                            <h4>Last 5 Sales</h4>
                            ${get_pi_table_html(sales, "sales")}
                        </div>
                    </div></div>
                `;

                field.$wrapper.html(html);
            }
        });
    });

    function get_pi_table_html(data, type) {

        if (data.length === 0) {
            return '<p style="padding:8px;text-align:center;color:#888;">No records found.</p>';
        }

        let html = `<table class="transaction-table">
            <thead>
                <tr>
                    <th>No</th>
                    <th>Date</th>
                    <th>${type === "purchase" ? "Supplier" : "Customer"}</th>
                    <th>UOM</th>
                    <th>Qty</th>
                    <th>Rate</th>
                </tr>
            </thead>
            <tbody>`;

        data.forEach(d => {
            html += `
                <tr>
                    <td>${type === "purchase" ? d.purchase_invoice_no : d.sales_invoice_no}</td>
                    <td>${frappe.datetime.str_to_user(d.posting_date)}</td>
                    <td>${type === "purchase" ? d.supplier : d.customer}</td>
                    <td>${d.uom}</td>
                    <td style="text-align:right;">${d.qty}</td>
                    <td data-rate="${d.rate}" data-item-code="${item_code}">${d.rate}</td>
                </tr>
            `;
        });

        html += '</tbody></table>';
        return html;
    }
}
