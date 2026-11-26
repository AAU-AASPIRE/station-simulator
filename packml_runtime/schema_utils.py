import json
import os
from pathlib import Path

from jsonschema import RefResolver

# Where the schemas are published (AAU-AASPIRE/mqtt_schemas); they refer to each other by these URLs. A reference to
# one is read from the schemas' directory, not fetched: the stations run without the internet.
PUBLISHED = os.environ.get("MQTT_SCHEMA_BASE", "https://aau-aaspire.github.io/mqtt_schemas").rstrip("/")


def load_schema(schema_path):
    if schema_path == None:
        return None

    try:
        with open(schema_path, 'r') as f:
            schema = json.load(f)

        # Relative references resolve in the schemas' directory; the published URLs to the files there.
        schema_dir = Path(schema_path).resolve().parent
        store = {}
        for local in schema_dir.glob("*.json"):
            try:
                store[f"{PUBLISHED}/{local.name}"] = json.loads(local.read_text(encoding="utf-8"))
            except ValueError:
                continue
        resolver = RefResolver(f'file://{schema_dir}/', schema, store=store)

        return schema, resolver
    except Exception as e:
        print(f"Error loading schema {schema_path}: {e}")
        return None, None
