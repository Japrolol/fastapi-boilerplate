import json
from pathlib import Path

from main import create_app


if __name__ == "__main__":
    app = create_app()
    schema_path = Path(__file__).resolve().parents[1] / "api-schema.json"
    schema_path.write_text(json.dumps(app.openapi(), indent=2), encoding="utf-8")
    print(f"OpenAPI schema written to {schema_path}")
