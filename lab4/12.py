import json

def deep_diff(obj1, obj2, path=""):
    differences = []

    # Get all unique keys from both objects
    keys = set(obj1.keys()) if isinstance(obj1, dict) else set()
    if isinstance(obj2, dict):
        keys.update(obj2.keys())

    for key in sorted(keys):  # sort for consistent order within recursion
        current_path = f"{path}.{key}" if path else key
        v1 = obj1.get(key, "<missing>") if isinstance(obj1, dict) else "<missing>"
        v2 = obj2.get(key, "<missing>") if isinstance(obj2, dict) else "<missing>"

        if v1 == "<missing>" and v2 == "<missing>":
            continue

        if isinstance(v1, dict) and isinstance(v2, dict):
            # Recursively compare nested objects
            differences.extend(deep_diff(v1, v2, current_path))
        elif v1 != v2:
            # Format values as compact JSON literals
            if v1 != "<missing>":
                v1 = json.dumps(v1, separators=(',', ':'))
            if v2 != "<missing>":
                v2 = json.dumps(v2, separators=(',', ':'))
            differences.append(f"{current_path} : {v1} -> {v2}")

    return differences


def main():
    obj1 = json.loads(input().strip())
    obj2 = json.loads(input().strip())

    diffs = deep_diff(obj1, obj2)

    if diffs:
        # Already sorted by path due to sorted keys + recursion
        for diff in diffs:
            print(diff)
    else:
        print("No differences")


if __name__ == "__main__":
    main()
