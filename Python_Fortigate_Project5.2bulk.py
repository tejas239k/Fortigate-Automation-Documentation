import requests
import urllib3

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

FORTIGATE_IP = "0.0.0.0"

TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

url = (
    f"https://{FORTIGATE_IP}"
    f"/api/v2/cmdb/firewall/address"
)

address_objects = [

    {
        "name": "WEB01",
        "subnet": "10.10.10.10 255.255.255.255"
    },

    {
        "name": "WEB02",
        "subnet": "10.10.10.11 255.255.255.255"
    },

    {
        "name": "WEB03",
        "subnet": "10.10.10.12 255.255.255.255"
    }

]

created_count = 0

failed_count = 0

successful_objects = []

failed_objects = []

for address in address_objects:

    payload = {

        "name": address["name"],

        "subnet": address["subnet"],

        "type": "ipmask"
    }

    try:

        response = requests.post(

            url,

            headers={
                "Authorization":
                f"Bearer {TOKEN}"
            },

            json=payload,

            verify=False

        )

        result = response.json()

        if result.get("status") == "success":

            created_count += 1

            successful_objects.append(
                address["name"]
            )

            print(
                f"✅ Created : "
                f"{address['name']}"
            )

        else:

            failed_count += 1

            failed_objects.append(
                address["name"]
            )

            print(
                f"❌ Failed : "
                f"{address['name']}"
            )

    except Exception as error:

        failed_count += 1

        failed_objects.append(
            address["name"]
        )

        print(
            f"❌ Error : "
            f"{address['name']}"
        )

        print(error)

print()

print("=" * 60)

print("BULK OBJECT CREATION REPORT")

print("=" * 60)

print(
    f"Created Successfully : "
    f"{created_count}"
)

print(
    f"Failed : "
    f"{failed_count}"
)

print("=" * 60)

print()

print("CREATED OBJECTS")

for obj in successful_objects:

    print(
        f"✅ {obj}"
    )

print()

print("FAILED OBJECTS")

for obj in failed_objects:

    print(
        f"❌ {obj}"
    )

print()

print("=" * 60)