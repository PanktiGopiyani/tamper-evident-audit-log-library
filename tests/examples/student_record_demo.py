
from auditlog.diff import generate_field_diff
from auditlog.chain import AuditLog
from auditlog.messages import get_message


# Existing student record
old_record = {
    "student_id": "STU101",
    "name": "Rahul",
    "course": "Python"
}

# Updated student record
new_record = {
    "student_id": "STU101",
    "name": "Amit",
    "course": "Python"
}

# Generate field-level changes
changes = generate_field_diff(old_record, new_record)

print("Student Record Changes:")

for change in changes:
    print(
        change.field_name,
        ":",
        change.old_value,
        "->",
        change.new_value
    )

# Create audit history
audit_log = AuditLog()

change_data = [
    {
        "field": change.field_name,
        "old_value": change.old_value,
        "new_value": change.new_value
    }
    for change in changes
]

audit_log.add_entry("STU101", change_data)

# Verify audit history
if audit_log.verify():
    print(get_message("en", "audit_success"))
else:
    print(get_message("en", "audit_failed"))
