import importlib

def classify(module_path, attr):
    try:
        module = importlib.import_module(module_path)
    except ModuleNotFoundError:
        return "MODULE_NOT_FOUND"

    if not hasattr(module, attr):
        return "ATTRIBUTE_NOT_FOUND"

    obj = getattr(module, attr)
    if callable(obj):
        return "CALLABLE"
    else:
        return "VALUE"

def main():
    n = int(input().strip())
    for _ in range(n):
        mod_path, attr = input().split()
        print(classify(mod_path, attr))

if __name__ == "__main__":
    main()

