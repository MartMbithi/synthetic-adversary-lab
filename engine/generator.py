import random, string

def _rand(n=12):
    return ''.join(random.choice(string.ascii_letters) for _ in range(n))

def GeneratePayloads(form):
    payload = {}
    for field in form["inputs"]:
        if not field["name"]:
            continue
        if field["type"] == "email":
            payload[field["name"]] = f"{_rand()}@example.test"
        elif field["type"] == "password":
            payload[field["name"]] = _rand(16)
        else:
            payload[field["name"]] = _rand()

    return [payload]
