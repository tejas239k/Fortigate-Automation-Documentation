import requests
import urllib3

# Disable SSL warning
urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

FORTIGATE_IP = "0.0.0.0"

TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

url = (
    f"https://{FORTIGATE_IP}"
    f"/api/v2/cmdb/system/interface"
)

try:

    response = requests.get(
        url,
        headers={
            "Authorization": f"Bearer {TOKEN}"
        },
        verify=False
    )

    result = response.json()

except Exception as error:

    print(f"Connection Failed: {error}")
    exit()

# print(result['results'][0])
for interface in result["results"]:

    print(f"Name        : {interface.get('name')}")
    print(f"Name: {interface['name']}")
    print(f"Status      : {interface.get('status')}")
    print(f"IP Address  : {interface.get('ip')}")
    print(f"IP: {interface['ip']}")
    print(f"Role        : {interface.get('role')}")
    print(f"Type        : {interface.get('type')}")
    print(f"Alias       : {interface.get('alias')}")
    print()

    print("=" * 60)