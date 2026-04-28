import frappe
from frappe.model.document import Document

class PatientVisit(Document):
    def validate(self):
        # Bonus: Prevent completion without notes
        if self.visit_status == "Completed" and not self.notes:
            frappe.throw("Please add Consultation Notes before marking the visit as Completed.")
