
from auditlog.chain import AuditLog


def test_audit_entry_is_created():
    log = AuditLog()

    entry = log.add_entry(
        "STU101",
        [{"field": "name", "old": "Rahul", "new": "Amit"}]
    )

    assert entry.record_id == "STU101"
    assert entry.sequence == 1
    assert len(entry.entry_hash) == 64


def test_valid_chain_verification():
    log = AuditLog()

    log.add_entry("STU101", [{"field": "name", "new": "Amit"}])
    log.add_entry("STU102", [{"field": "grade", "new": "A"}])

    assert log.verify() is True


def test_tampering_is_detected():
    log = AuditLog()

    entry = log.add_entry(
        "STU101",
        [{"field": "name", "new": "Rahul"}]
    )

    entry.changes[0]["new"] = "Amit"

    assert log.verify() is False
