
from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class FieldChange:
    """Represents a change made to one record field."""

    field_name: str
    old_value: Any
    new_value: Any
    old_exists: bool
    new_exists: bool


def generate_field_diff(
    old_record: Mapping[str, Any],
    new_record: Mapping[str, Any],
) -> list[FieldChange]:
    """
    Compare two records and return only the changed fields.

    A field added or removed is also treated as a change.
    """

    if not isinstance(old_record, Mapping):
        raise TypeError("old_record must be a mapping")

    if not isinstance(new_record, Mapping):
        raise TypeError("new_record must be a mapping")

    if not all(isinstance(key, str) for key in old_record):
        raise TypeError("All old record field names must be strings")

    if not all(isinstance(key, str) for key in new_record):
        raise TypeError("All new record field names must be strings")

    changes = []

    all_fields = sorted(set(old_record) | set(new_record))

    for field in all_fields:
        old_exists = field in old_record
        new_exists = field in new_record

        old_value = old_record.get(field)
        new_value = new_record.get(field)

        if old_exists != new_exists or old_value != new_value:
            changes.append(
                FieldChange(
                    field_name=field,
                    old_value=old_value,
                    new_value=new_value,
                    old_exists=old_exists,
                    new_exists=new_exists,
                )
            )

    return changes
