import requests
import urllib3

urllib3.disable_warnings()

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

# print(response.json())
data = response.json()

print("\n========== FIREWALL POLICIES ==========\n")

for policy in data["results"]:
    print(f"Policy ID : {policy['policyid']}")
    print(f"Name      : {policy['name']}")
    print(f"Source    : {policy['srcintf'][0]['name']}")
    print(f"Destination: {policy['dstintf'][0]['name']}")
    print(f"Action    : {policy['action']}")
    print(f"Status    : {policy['status']}")
    print("-" * 40)

    print(f"\nTotal Policies Found: {len(data['results'])}")