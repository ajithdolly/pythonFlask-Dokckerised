from flask import Flask
from app  import app
BASE_URL = "http://127.0.0.1:8080"

def generate_curls(flask_app):
    for rule in flask_app.url_map.iter_rules():
        # skip static files
        if "static" in rule.endpoint:
            continue

        methods = [m for m in rule.methods if m in ["GET", "POST", "PUT", "DELETE", "PATCH"]]
        url = f"{BASE_URL}{rule.rule}"

        for method in methods:
            if method == "GET":
                print(f"curl -X GET {url}")
            elif method == "POST":
                print(f"curl -X POST {url} -H 'Content-Type: application/json' -d '{{\"key\":\"value\"}}'")
            elif method == "PUT":
                print(f"curl -X PUT {url} -H 'Content-Type: application/json' -d '{{\"key\":\"value\"}}'")
            elif method == "DELETE":
                print(f"curl -X DELETE {url}")

if __name__ == "__main__":
    generate_curls(app)
