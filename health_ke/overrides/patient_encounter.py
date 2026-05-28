import frappe
from healthcare.healthcare.doctype.patient_encounter.patient_encounter import PatientEncounter

class CustomPatientEncounter(PatientEncounter):

    def validate(self):
        self.remove_empty_child_rows()
        super().validate()

    def remove_empty_child_rows(self):
        self.lab_test_prescription = [
            row for row in self.lab_test_prescription
            if row.get('lab_test_code')
        ]
        self.drug_prescription = [
            row for row in self.drug_prescription
            if row.get('drug_code')
        ]