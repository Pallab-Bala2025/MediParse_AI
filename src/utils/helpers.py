import phonenumbers


def normalize_phone(phone, country="GH"):
    """
    Convert phone number to E164 format
    Example: 0241234567 → +233241234567
    """

    try:
        parsed = phonenumbers.parse(phone, country)

        return phonenumbers.format_number(
            parsed,
            phonenumbers.PhoneNumberFormat.E164
        )

    except:
        return ""


def get_country_code(country):
    """
    Convert country name to ISO alpha-2 code
    Example: Ghana → GH
    """

    mapping = {
        "Ghana": "GH",
        "India": "IN"
    }

    return mapping.get(country, "")