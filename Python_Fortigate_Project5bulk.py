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
        "subnet": "110.100.100.120 255.255.255.255"
    },

    {
        "name": "WEB02",
        "subnet": "110.100.100.121 255.255.255.255"
    },

    {
        "name": "WEB03",
        "subnet": "110.100.100.122 255.255.255.255"
    }

]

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

        print()

        print(
            f"Created: "
            f"{address['name']}"
        )

        print(
            f"Status: "
            f"{response.status_code}"
        )

        print("-" * 50)

    except Exception as error:

        print(
            f"Failed: "
            f"{address['name']}"
        )

        print(error)