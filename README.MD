# Prediction Cache System

Request → Cache Lookup → **[HIT]** → Return cached result  
                       → **[MISS]** → Run model → Store in cache → Return result

**Current:** hash-based cache only (exact match on input + model version).

**Planned:** semantic and hybrid caching — to be added as you build them out.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

## Example

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"input_data": {"feature_a": 1, "feature_b": "x"}}'
```

Repeat the same request — the second call should return `"cache_hit": true`.

## Config (env)

| Variable | Default | Description |
|----------|---------|-------------|
| `PCS_MODEL_VERSION` | `v1` | Included in hash cache keys |
