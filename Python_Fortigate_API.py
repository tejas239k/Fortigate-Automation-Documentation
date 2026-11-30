# import requests

# FORTIGATE_IP = "0.0.0.0"

# TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

# url = f"https://{FORTIGATE_IP}/api/v2/cmdb/firewall/policy"

# response = requests.get(
#     url,
#     headers={
#         "Authorization": f"Bearer {TOKEN}"
#     },
#     verify=False
# )

# result = response.json()

# print("=" * 60)
# print("FORTIGATE POLICY REPORT")
# print("=" * 60)

# print(f"Serial Number : {result['serial']}")
# print(f"Version       : {result['version']}")
# print(f"Policy Count  : {result['matched_count']}")
# print(f"Status        : {result['status']}")

# print("=" * 60)

# for policy in result["results"]:
#     print(f" Policy_ID : {policy['policyid']}")
#     print(f" Name : {policy['name']}")
#     print(f" Status: {policy['status']}")
#     print(f" Action : {policy['action']}")
#     print(f"SrcInt : {policy['srcintf'][0]['name']}")
#     print(f"DstInt: {policy['dstintf'][0]['name']}")
#     print(f"SrcAddr: {policy['srcaddr'][0]['name']}")
#     print("=" * 60)

###############################################################

import requests

FORTIGATE_IP = "0.0.0.0"

TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

url = f"https://{FORTIGATE_IP}/api/v2/cmdb/firewall/policy"

response = requests.get(
    url,
    headers={
        "Authorization": f"Bearer {TOKEN}"
    },
    verify=False
)

result = response.json()

print("=" * 60)
print("FORTIGATE POLICY REPORT")
print("=" * 60)

print(f"Firewall Version : {result['version']}")
print(f"Firewall Serial  : {result['serial']}")
print(f"Policy Count     : {result['matched_count']}")

print()

for policy in result["results"]:

    print("-" * 60)

    print(f"Policy ID : {policy['policyid']}")
    print(f"Name      : {policy['name']}")
    print(f"Status    : {policy['status']}")
    print(f"Action    : {policy['action']}")

    print(
        f"Src Intf  : "
        f"{policy['srcintf'][0]['name']}"
    )

    print(
        f"Dst Intf  : "
        f"{policy['dstintf'][0]['name']}"
    )

    print(
        f"Src Addr  : "
        f"{policy['srcaddr'][0]['name']}"
    )

    print(
        f"Dst Addr  : "
        f"{policy['dstaddr'][0]['name']}"
    )

    print(
        f"Service   : "
        f"{policy['service'][0]['name']}"
    )

    print(f"NAT       : {policy['nat']}")