import ast


def get_entity_type(row):
    """
    Improved entity detection
    """

    facility = row.get("facilityTypeId", "")
    mission = row.get("missionStatement", "")

    if facility and facility.strip() != "":
        return "Facility"

    elif mission and mission.strip() != "":
        return "NGO"

    else:
        return "Other"


def structured_parse(row):
    """
    Extract structured fields with better handling
    """

    # 🔹 Fix phone list issue
    phone_raw = row.get("phone_numbers", "")

    try:
        phone_list = ast.literal_eval(phone_raw) if phone_raw else []
        phone = phone_list[0] if isinstance(phone_list, list) and phone_list else ""
    except:
        phone = phone_raw

    data = {
        "name": row.get("name", ""),
        "city": row.get("address_city", ""),
        "state": row.get("address_stateOrRegion", ""),
        "country": row.get("address_country", ""),
        "phone": phone,
        "email": row.get("email", ""),
        "website": row.get("officialWebsite", ""),
        "description": row.get("description", "")
    }

    return data