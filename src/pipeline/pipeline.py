from src.extraction.structured_extractor import get_entity_type, structured_parse
from src.utils.helpers import normalize_phone, get_country_code


def process_row(row):
    """
    Process one row of dataset
    """

    # 1. Identify entity type
    entity_type = get_entity_type(row)

    # 2. Extract structured data
    structured = structured_parse(row)

    # 3. Normalize phone
    phone = normalize_phone(structured["phone"])

    # 4. Get country code
    country_code = get_country_code(structured["country"])

    # 5. Prepare final output (LLM part will be added later)
    result = {
        "entity_type": entity_type,
        "name": structured["name"],
        "city": structured["city"],
        "state": structured["state"],
        "country": structured["country"],
        "country_code": country_code,
        "phone": phone,
        "email": structured["email"],
        "website": structured["website"],
        "description": structured["description"],

        # Placeholder for next step (LLM)
        "equipment": [],
        "procedure": [],
        "capability": []
    }

    return result