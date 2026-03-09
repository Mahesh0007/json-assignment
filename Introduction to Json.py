import json

# ── Task 1 — Build a JSON Structure ──────────────────────────────────────────
user_profile = {
    "name": "Alice",
    "age": 25,
    "email": "alice@example.com",
    "is_active": True,
    "skills": ["Python", "SQL", "JSON"]
}

print("=== Task 1 ===")
print(json.dumps(user_profile, indent=2))


# ── Task 2 — Parse an API Response ───────────────────────────────────────────
response = '{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'

parsed = json.loads(response)
username = parsed["data"]["username"]
score = parsed["data"]["score"]

print("\n=== Task 2 ===")
print(username)
print(score)
print(f"User {username} scored {score} points")


# ── Task 3 — Handle Nested JSON ───────────────────────────────────────────────
data = {
    "name": "Priya",
    "address": {
        "city": "Bengaluru",
        "state": "Karnataka",
        "zip": "560001"
    }
}

print("\n=== Task 3 ===")
print(data["address"]["city"])
print(data["address"]["zip"])

data["address"]["country"] = "India"
print(json.dumps(data, indent=2))
