
def generate_changelog(old_data, new_data):

    changes = {}

    for key in new_data:

        if old_data.get(key) != new_data.get(key):

            changes[key] = {
                "old": old_data.get(key),
                "new": new_data.get(key)
            }

    return changes