frappe.ui.form.on('Patient Encounter', {
    before_save(frm) {
        remove_empty_rows(frm, 'lab_test_prescription', 'lab_test_code');
        remove_empty_rows(frm, 'drug_prescription', 'drug_code');
    }
});

function remove_empty_rows(frm, table_field, key_field) {
    const clean = (frm.doc[table_field] || []).filter(row => row[key_field]);
    frm.doc[table_field] = clean;
    frm.refresh_field(table_field);
}