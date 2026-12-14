
from auditlog.diff import generate_field_diff


def test_detects_updated_field():
    old_record = {"name": "Rahul", "age": 20}
    new_record = {"name": "Amit", "age": 20}

    changes = generate_field_diff(old_record, new_record)

    assert len(changes) == 1
    assert changes[0].field_name == "name"
    assert changes[0].old_value == "Rahul"
    assert changes[0].new_value == "Amit"


def test_detects_added_field():
    old_record = {"name": "Rahul"}
    new_record = {"name": "Rahul", "city": "Vadodara"}

    changes = generate_field_diff(old_record, new_record)

    assert len(changes) == 1
    assert changes[0].field_name == "city"
    assert changes[0].new_exists is True


def test_detects_removed_field():
    old_record = {"name": "Rahul", "age": 20}
    new_record = {"name": "Rahul"}

    changes = generate_field_diff(old_record, new_record)

    assert len(changes) == 1
    assert changes[0].field_name == "age"
    assert changes[0].old_exists is True
    assert changes[0].new_exists is False


def test_no_changes():
    record = {"name": "Rahul", "age": 20}

    changes = generate_field_diff(record, record)

    assert changes == []
