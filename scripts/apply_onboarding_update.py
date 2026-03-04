
def apply_onboarding_update(old_memo, onboarding_data):

    updated = old_memo.copy()

    for key in onboarding_data:

        if key in updated:

            if isinstance(updated[key], dict):

                updated[key].update(onboarding_data[key])

            else:

                updated[key] = onboarding_data[key]

        else:
            updated[key] = onboarding_data[key]

    return updated