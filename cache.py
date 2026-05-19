import hashlib, json

def make_cache_key(input_data: dict, model_version: str) -> str:
    # Normalize + hash the input
    normalized = json.dumps(input_data, sort_keys=True)
    payload = f"{model_version}:{normalized}"
    return hashlib.sha256(payload.encode()).hexdigest()