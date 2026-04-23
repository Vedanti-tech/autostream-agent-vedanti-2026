import json

def load_data():
    with open("rag_data.json", "r") as f:
        return json.load(f)

def get_pricing_info():
    data = load_data()
    return data["pricing"]

def get_policy_info():
    data = load_data()
    return data["policies"]