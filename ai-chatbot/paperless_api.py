
import os
import requests
from dotenv import load_dotenv

load_dotenv()

PAPERLESS_URL = os.getenv("PAPERLESS_URL")
PAPERLESS_TOKEN = os.getenv("PAPERLESS_TOKEN")

# Connect to Paperless API
def get_documents():
    headers = {
        "Authorization": f"Token {PAPERLESS_TOKEN}"
    }

    url = f"{PAPERLESS_URL}/api/documents/"
    documents = []

    while url:
        response = requests.get(
            url, headers=headers, timeout=30
        )
        response.raise_for_status()

        data = response.json()
        documents.extend(data["results"])
        url = data.get("next")

    return documents


# Test the connection
if __name__ == "__main__":
    documents = get_documents()

    print("Paperless API connected successfully!")
    print("Total documents:", len(documents))

    for doc in documents:
        print("Document:", doc["title"])
