
import os
import requests

VAULT_ADDR = os.getenv(
    "VAULT_ADDR",
    "http://127.0.0.1:8200"
)

VAULT_TOKEN = os.getenv("VAULT_TOKEN")

def get_secret():

    if not VAULT_TOKEN:
        raise RuntimeError("VAULT_TOKEN is not configured")

    url = f"{VAULT_ADDR}/v1/secret/data/myapp"

    headers = {
        "X-Vault-Token": VAULT_TOKEN
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()["data"]["data"]

    print("Vault connection successful!")
    print("Username:", data["username"])
    print("Password: Retrieved securely")

if __name__ == "__main__":
    get_secret()
