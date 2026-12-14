
MESSAGES = {
    "en": {
        "audit_success": "Audit history verified successfully.",
        "audit_failed": "Audit history verification failed.",
        "record_updated": "Record updated successfully."
    },
    "hi": {
        "audit_success": "ऑडिट इतिहास सफलतापूर्वक सत्यापित हुआ।",
        "audit_failed": "ऑडिट इतिहास का सत्यापन विफल हुआ।",
        "record_updated": "रिकॉर्ड सफलतापूर्वक अपडेट हुआ।"
    },
    "gu": {
        "audit_success": "ઓડિટ ઇતિહાસ સફળતાપૂર્વક ચકાસાયો.",
        "audit_failed": "ઓડિટ ઇતિહાસની ચકાસણી નિષ્ફળ ગઈ.",
        "record_updated": "રેકોર્ડ સફળતાપૂર્વક અપડેટ થયો."
    }
}


def get_message(language, key):
    language_messages = MESSAGES.get(language, MESSAGES["en"])
    return language_messages.get(key, MESSAGES["en"].get(key, key))
