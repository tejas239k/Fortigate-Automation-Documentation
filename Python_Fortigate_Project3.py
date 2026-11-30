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
    f"/api/v2/cmdb/firewall/address"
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

# print(result)

print("*"*60)
print("Fortigate Inventory for Address Object")
# print(f"Name: {result['name']}")
print(f"Serial: {result['serial']}")
print(f"Version: {result['version']}")
print(f"Subnet_Count: {result['matched_count']}")
print("*"*60)

# for address in result['results']:
#     try:
#         print(f"Name: {address['name']}")
#         print(f"Type: {address['type']}")
#         print(f"Subnet: {address['subnet']}")
#         print("="*60)
#     except Exception as error:
#         print(f"NO Subnet found!!")
#         print("="*60)

for address in result["results"]:
    if "subnet" in address:
        print(f"Name: {address['name']}")
        print(f"Type: {address['type']}")
        print(f"Subnet: {address['subnet']}")
        print("="*60)
    else:
        print(f"Name: {address['name']}")
        print(f"Type: {address['type']}")
        print(f"Subnet Not Found!!")
        print("="*60)
        

