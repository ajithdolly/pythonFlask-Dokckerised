from flask import Flask
from app import app  # Import the flask app

BASE_URL = "http://127.0.0.1:8080"

def dummy_value_for_param(param_name):
    if "id" in param_name.lower():
        return "123"
    elif "name" in param_name.lower():
        return "example"
    elif "page" in param_name.lower():
        return "1"
    elif "limit" in param_name.lower():
        return "10"
    return "value"

def replace_path_params(rule):
    """
    Replace <param> in URL rule with dummy values.
    Example: /user/<id> → /user/123
    """
    import re
    return re.sub(r"<([^>]+)>",
                  lambda m: dummy_value_for_param(m.group(1)),
                  rule)

def generate_curls(flask_app):
    for rule in flask_app.url_map.iter_rules():
        # skip static routes
        if "static" in rule.endpoint:
            continue

        methods = [m for m in rule.methods if m in ["GET", "POST", "PUT", "DELETE", "PATCH"]]

        # Replace path params with dummy values (if any)
        url = f"{BASE_URL}{replace_path_params(rule.rule)}"

        for method in methods:
            if method == "GET":
                print(f"curl -X GET '{url}'")
            elif method == "POST":
                print(f"curl -X POST '{url}' -H 'Content-Type: application/json' -d '{{\"key\":\"value\"}}'")
            elif method == "PUT":
                print(f"curl -X PUT '{url}' -H 'Content-Type: application/json' -d '{{\"key\":\"value\"}}'")
            elif method == "PATCH":
                print(f"curl -X PATCH '{url}' -H 'Content-Type: application/json' -d '{{\"key\":\"value\"}}'")
            elif method == "DELETE":
                print(f"curl -X DELETE '{url}'")

if __name__ == "__main__":
    generate_curls(app)
