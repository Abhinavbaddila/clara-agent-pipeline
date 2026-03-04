import os
import json

from extract_demo_data import extract_demo_data
from generate_agent_prompt import generate_agent_spec
from apply_onboarding_update import apply_onboarding_update
from changelog_generator import generate_changelog


def run_demo_pipeline(transcript, account_id):

    memo = extract_demo_data(transcript, account_id)

    agent = generate_agent_spec(memo, "v1")

    path = f"outputs/accounts/{account_id}/v1"

    os.makedirs(path, exist_ok=True)

    with open(f"{path}/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    with open(f"{path}/agent_spec.json", "w") as f:
        json.dump(agent, f, indent=4)

    print("Demo pipeline finished")


def run_onboarding_pipeline(account_id, onboarding_updates):

    with open(f"outputs/accounts/{account_id}/v1/memo.json") as f:
        old_memo = json.load(f)

    updated_memo = apply_onboarding_update(old_memo, onboarding_updates)

    agent_v2 = generate_agent_spec(updated_memo, "v2")

    path = f"outputs/accounts/{account_id}/v2"

    os.makedirs(path, exist_ok=True)

    with open(f"{path}/memo.json", "w") as f:
        json.dump(updated_memo, f, indent=4)

    with open(f"{path}/agent_spec.json", "w") as f:
        json.dump(agent_v2, f, indent=4)

    changelog = generate_changelog(old_memo, updated_memo)

    with open(f"outputs/accounts/{account_id}/changelog.json", "w") as f:
        json.dump(changelog, f, indent=4)

    print("Onboarding update applied")


if __name__ == "__main__":

    demo_transcript = """
    Our company name is Alpha Fire Protection.
    We handle sprinkler repairs and fire alarms.
    Emergencies include sprinkler leaks or alarms triggered.
    Business hours are 8 AM to 5 PM.
    Emergency calls should transfer to dispatch.
    """

    run_demo_pipeline(demo_transcript, "account_001")

    onboarding_updates = {
        "business_hours": {
            "days": ["monday","tuesday","wednesday","thursday","friday"],
            "start": "8 AM",
            "end": "6 PM",
            "timezone": "America/New_York"
        },
        "integration_constraints": [
            "Never create sprinkler jobs in ServiceTrade"
        ]
    }

    run_onboarding_pipeline("account_001", onboarding_updates)