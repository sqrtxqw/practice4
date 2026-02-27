import json

def apply_patch(source, patch):
    if not isinstance(source, dict) or not isinstance(patch, dict):
        # If either is not a dict, replace source with patch (but if patch is None, we handle above)
        return patch

    result = source.copy()

    for key, value in patch.items():
        if value is None:
            # Remove key if patch value is null
            result.pop(key, None)
        elif key in result and isinstance(result[key], dict) and isinstance(value, dict):
            # Recursively patch nested objects
            result[key] = apply_patch(result[key], value)
        else:
            # Otherwise replace with patch value
            result[key] = value

    return result

def main():
    source = json.loads(input().strip())
    patch = json.loads(input().strip())

    patched = apply_patch(source, patch)

    # Sort keys lexicographically and output compact JSON
    print(json.dumps(patched, separators=(',', ':'), sort_keys=True))

if __name__ == "__main__":
    main()