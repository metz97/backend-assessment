import os
import dlt
import requests

MOCK_SERVER_URL = os.environ.get("MOCK_SERVER_URL", "http://mock-server:5000")

@dlt.source
def customer_source():
    @dlt.resource(
        name="customers",
        write_disposition="merge",
        primary_key="customer_id",
        columns={
            "date_of_birth": {"data_type": "date"},
            "created_at": {"data_type": "timestamp"},
            "account_balance": {"data_type": "decimal"}
        }
    )
    def fetch_customers():
        page = 1
        limit = 10

        while True:
            url = f"{MOCK_SERVER_URL}/api/customers?page={page}&limit={limit}"
            try:
                response = requests.get(url)
                response.raise_for_status()
                data = response.json()
            except Exception as e:
                print(f"Error fetching data: {e}")
                break

            records = data.get("data", [])
            if not records:
                break

            from datetime import datetime
            for record in records:
                if record.get("date_of_birth"):
                    record["date_of_birth"] = datetime.strptime(record["date_of_birth"], "%Y-%m-%d").date()
                if record.get("created_at"):
                    record["created_at"] = datetime.fromisoformat(record["created_at"].replace("Z", "+00:00"))

            yield records

            if len(records) < limit:
                break

            page += 1

    return fetch_customers()
