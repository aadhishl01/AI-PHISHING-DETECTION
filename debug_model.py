import requests
import json

# The user's input
text_input = "Delivery Notice: Your parcel is on hold due to incorrect address.\nUpdate address here:\nhttp://parcel-tracking-update.example/verify"
url_input = "http://parcel-tracking-update.example/verify"

print("--- Testing Text Model ---")
try:
    response = requests.post("http://localhost:8000/scan/text", json={"text": text_input})
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Text scan failed: {e}")

print("\n--- Testing URL Model ---")
try:
    response = requests.post("http://localhost:8000/scan/url", json={"url": url_input})
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"URL scan failed: {e}")
