import os
import json

from run_pipeline import run_demo_pipeline, run_onboarding_pipeline


DEMO_FOLDER = "dataset/demo_calls"
ONBOARDING_FOLDER = "dataset/onboarding_calls"


def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def process_demo_calls():

    files = os.listdir(DEMO_FOLDER)

    for i, file in enumerate(files):

        account_id = f"account_{i+1:03d}"

        transcript = read_file(f"{DEMO_FOLDER}/{file}")

        print(f"Processing demo call for {account_id}")

        run_demo_pipeline(transcript, account_id)


def process_onboarding_calls():

    files = os.listdir(ONBOARDING_FOLDER)

    for i, file in enumerate(files):

        account_id = f"account_{i+1:03d}"

        text = read_file(f"{ONBOARDING_FOLDER}/{file}")

        onboarding_update = {
            "notes": text
        }

        print(f"Processing onboarding update for {account_id}")

        run_onboarding_pipeline(account_id, onboarding_update)


if __name__ == "__main__":

    process_demo_calls()

    process_onboarding_calls()

    print("All dataset processed successfully.")