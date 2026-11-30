import requests

FORTIGATE_IP = "0.0.0.0"
API_TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

url = f"https://{FORTIGATE_IP}/api/v2/cmdb/firewall/policy"

response = requests.get(
    url,
    headers=headers,
    verify=False
)

print(response.json())