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
    f"/api/v2/cmdb/firewall/policy"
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

# ==========================
# Counters
# ==========================

total_policies = 0

service_all_policies = 0

nat_disabled_policies = 0

disabled_policies = 0

any_any_policies = 0

print("\n")
print("=" * 60)
print("FORTIGATE SECURITY POLICY AUDIT")
print("=" * 60)

print(f"Firewall Version : {result['version']}")
print(f"Firewall Serial  : {result['serial']}")
print(f"Policy Count     : {result['matched_count']}")

print("=" * 60)

# ==========================
# Policy Audit Loop
# ==========================

for policy in result["results"]:

    total_policies += 1

    src_addr = policy["srcaddr"][0]["name"]

    dst_addr = policy["dstaddr"][0]["name"]

    service_name = policy["service"][0]["name"]

    nat_status = policy["nat"]

    policy_status = policy["status"]

    # ==========================
    # Disabled Policy Check
    # ==========================

    if policy_status == "disable":

        disabled_policies += 1

        print("\n[DISABLED POLICY FOUND]")

        print(
            f"Policy ID   : {policy['policyid']}"
        )

        print(
            f"Policy Name : {policy['name']}"
        )

        print("-" * 60)

    # ==========================
    # Service ALL Check
    # ==========================

    if service_name == "ALL":

        service_all_policies += 1

    # ==========================
    # NAT Disabled Check
    # ==========================

    if nat_status == "disable":

        nat_disabled_policies += 1

    # ==========================
    # Any-Any-ALL Check
    # ==========================

    if (
        src_addr == "all"
        and
        dst_addr == "all"
        and
        service_name == "ALL"
    ):

        any_any_policies += 1

        print("\n[HIGH RISK POLICY FOUND]")

        print(
            f"Policy ID   : {policy['policyid']}"
        )

        print(
            f"Policy Name : {policy['name']}"
        )

        print(
            f"Source      : {src_addr}"
        )

        print(
            f"Destination : {dst_addr}"
        )

        print(
            f"Service     : {service_name}"
        )

        print(
            f"NAT         : {nat_status}"
        )

        print("-" * 60)

# ==========================
# Final Summary
# ==========================

print("\n")
print("=" * 60)

print("AUDIT SUMMARY")

print("=" * 60)

print(
    f"Total Policies        : "
    f"{total_policies}"
)

print(
    f"Any-Any Policies      : "
    f"{any_any_policies}"
)

print(
    f"Service=ALL Policies  : "
    f"{service_all_policies}"
)

print(
    f"NAT Disabled Policies : "
    f"{nat_disabled_policies}"
)

print(
    f"Disabled Policies     : "
    f"{disabled_policies}"
)

print("=" * 60)