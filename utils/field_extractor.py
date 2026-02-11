def extract_fields(obj, path=""):
    fields = []

    if isinstance(obj, dict):
        for k, v in obj.items():
            fields += extract_fields(v, f"{path}.{k}" if path else k)

    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            fields += extract_fields(v, f"{path}[{i}]")

    else:
        fields.append((path, obj))

    return fields


def inject_value(obj, path, payload):
    parts = path.replace("]", "").replace("[", ".").split(".")

    ref = obj
    for p in parts[:-1]:
        if p.isdigit():
            ref = ref[int(p)]
        else:
            ref = ref[p]

    last = parts[-1]
    if last.isdigit():
        ref[int(last)] = payload
    else:
        ref[last] = payload
