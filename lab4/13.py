import json
import re

def resolve_query(data, query):
    # Split query by dots and brackets
    # Example: "user.friends[0].name" -> ["user", "friends", "0", "name"]
    parts = re.split(r'[.\[\]]+', query)
    # Remove any empty strings from split (e.g., trailing bracket)
    parts = [p for p in parts if p]

    current = data
    for part in parts:
        if isinstance(current, dict) and part in current:
            current = current[part]
        elif isinstance(current, list) and part.isdigit():
            idx = int(part)
            if 0 <= idx < len(current):
                current = current[idx]
            else:
                return "NOT_FOUND"
        else:
            return "NOT_FOUND"

    # Return compact JSON serialization
    return json.dumps(current, separators=(',', ':'))


def main():
    data = json.loads(input().strip())
    n = int(input().strip())

    for _ in range(n):
        query = input().strip()
        result = resolve_query(data, query)
        print(result)


if __name__ == "__main__":
    main()
