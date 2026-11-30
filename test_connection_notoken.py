import requests

FORTIGATE_IP = "0.0.0.0"

url = f"https://{FORTIGATE_IP}"

try:
    response = requests.get(
        "https://0.0.0.0/api/v2/cmdb/firewall/address",
        verify=False
    )

    print("Connected successfully!")
    print("Status Code:", response.status_code)

except Exception as e:
    print("Connection failed:")
    print(e)