
import re
from schema import create_empty_account


def extract_demo_data(transcript, account_id):

    account = create_empty_account(account_id)

    text = transcript.lower()

    # Company Name
    company_match = re.search(r"company name is ([a-zA-Z\s]+)", text)
    if company_match:
        account["company_name"] = company_match.group(1).strip()
    else:
        account["questions_or_unknowns"].append("company_name not mentioned")

    # Services
    services = []

    if "sprinkler" in text:
        services.append("sprinkler systems")

    if "fire alarm" in text:
        services.append("fire alarm systems")

    if "extinguisher" in text:
        services.append("fire extinguishers")

    account["services_supported"] = services

    # Emergency triggers
    emergencies = []

    if "leak" in text:
        emergencies.append("sprinkler leak")

    if "alarm triggered" in text:
        emergencies.append("fire alarm triggered")

    if "emergency" in text:
        emergencies.append("caller reports emergency")

    account["emergency_definition"] = emergencies

    # Business hours
    hours_match = re.search(r"(\d+\s?am)\s?to\s?(\d+\s?pm)", text)

    if hours_match:
        account["business_hours"]["start"] = hours_match.group(1)
        account["business_hours"]["end"] = hours_match.group(2)
        account["business_hours"]["days"] = [
            "monday",
            "tuesday",
            "wednesday",
            "thursday",
            "friday"
        ]
    else:
        account["questions_or_unknowns"].append("business hours not mentioned")

    # Emergency routing
    if "transfer to dispatch" in text:
        account["emergency_routing_rules"]["primary_contact"] = "dispatch"
        account["emergency_routing_rules"]["routing_order"] = ["dispatch"]

    # Notes
    account["notes"] = "Generated from demo call transcript"

    return account