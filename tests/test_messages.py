
from auditlog.messages import get_message


def test_english_message():
    assert get_message("en", "audit_success") == "Audit history verified successfully."


def test_hindi_message():
    assert get_message("hi", "audit_success")


def test_gujarati_message():
    assert get_message("gu", "audit_success")


def test_unknown_language_uses_english():
    assert get_message("fr", "audit_success") == "Audit history verified successfully."
