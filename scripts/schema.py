

import copy

ACCOUNT_MEMO_TEMPLATE = {
    "account_id": "",
    "company_name": "",
    "business_hours": {
        "days": [],
        "start": "",
        "end": "",
        "timezone": ""
    },
    "office_address": "",
    "services_supported": [],
    "emergency_definition": [],
    "emergency_routing_rules": {
        "primary_contact": "",
        "secondary_contact": "",
        "routing_order": [],
        "fallback_action": ""
    },
    "non_emergency_routing_rules": {
        "collect_details": True,
        "schedule_callback": True,
        "dispatch_required": False
    },
    "call_transfer_rules": {
        "timeout_seconds": 60,
        "retry_attempts": 1,
        "failure_message": "If transfer fails, apologize and assure follow-up."
    },
    "integration_constraints": [],
    "after_hours_flow_summary": "",
    "office_hours_flow_summary": "",
    "questions_or_unknowns": [],
    "notes": ""
}

def create_empty_account(account_id):
    account = copy.deepcopy(ACCOUNT_MEMO_TEMPLATE)
    account["account_id"] = account_id
    return account