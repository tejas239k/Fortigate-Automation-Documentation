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

payload = {

    "name": "TEST_API_SERVER",

    "subnet":
    "110.100.100.120 255.255.255.255",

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

    print(
        f"Status Code: "
        f"{response.status_code}"
    )

    print(response.text)

except Exception as error:

    print(
        f"Error: {error}"
    )