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

# print(response.json())

data = response.json()

print("\n========== ADDRESS OBJECT ==========\n")
for address in data["results"]:

    print(f"Policyid      : {address['policyid']}")
    print(f"Name      : {address['name']}")
    print(f"Status     : {address['status']}")
    print(f"Srcintf  : {address['srcintf'][0]['name']}")
    print(f"Dstintf    : {address['dstintf'][0]['name']}")
    print("-" * 40)