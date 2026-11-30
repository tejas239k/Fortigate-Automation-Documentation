import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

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
# print(result)

for policy in result["results"]:
    # if policy['service'][0]['name'] != 'ALL':
    #     print(f"Policy ID: {policy['policyid']}")
    #     print(f"Policy_Name: {policy['name']}")
    #     print(f"This Policy has Service set to ALL")

    # if policy['dstaddr'][0]['name'] == 'all':
    #     print(f"Policy ID: {policy['policyid']}")
    #     print(f"This Policy has Destination as all")

    if policy['srcaddr'][0]['name'] == 'all':
        if policy['dstaddr'][0]['name'] == 'all':
            if policy['service'][0]['name'] == "ALL":
                print(f"Policy ID: {policy['policyid']}")
                print(f"Policy_Name: {policy['name']}")
                print(f"This Policy has Source and Destination as all")
                print(f"This Policy has Service ALL")
                print("=" * 50)
    

