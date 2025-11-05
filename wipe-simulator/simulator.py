import requests
import time
import random
import string

# The URL of our backend's new POST endpoint (we will create this)
API_ENDPOINT = "http://localhost:5000/api/certificates"

def generate_certificate_id():
    """Generates a random, unique ID for the certificate."""
    prefix = "SIH-AMR"
    random_part = ''.join(random.choices(string.digits, k=4))
    return f"{prefix}-{random_part}"

def run_simulation():
    """Simulates the wipe process and logs the certificate to the backend."""
    print("--- SurakshaErase Wipe Simulator ---")
    print("Starting secure wipe process...")

    # Simulate a delay for the wipe
    for i in range(101):
        time.sleep(0.05) # 5-second total delay
        print(f"Progress: {i}%", end='\r')
    print("\nWipe simulation complete!")

    # Generate certificate data
    cert_id = generate_certificate_id()
    device_info = {
        "certificateId": cert_id,
        "deviceSerial": f"LAPTOP-{''.join(random.choices(string.ascii_uppercase + string.digits, k=8))}",
        "wipeMethod": "NIST 800-88 Purge (Simulated)"
    }

    print(f"Generated Certificate Data: {device_info}")
    print("Logging certificate to the central server...")

    try:
        # Send the data to our backend API
        response = requests.post(API_ENDPOINT, json=device_info)
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)

        print("\n✅ SUCCESS!")
        print(f"Successfully logged certificate to the server.")
        print(f"Your unique Certificate ID is: {cert_id}")
        print("\nGo to the web portal to verify this ID now!")

    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERROR: Could not connect to the server.")
        print(f"Please ensure your Node.js server is running.")
        print(f"Error details: {e}")

if __name__ == "__main__":
    run_simulation()