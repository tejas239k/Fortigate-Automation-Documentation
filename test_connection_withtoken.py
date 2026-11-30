import requests

FORTIGATE_IP = "0.0.0.0"
API_TOKEN = "Gwjf1ryHjQQnf363kyp8qhcj4t07kr"

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

url = f"https://{FORTIGATE_IP}/api/v2/monitor/system/status"

response = requests.get(
    url,
    headers=headers,
    verify=False
)

# data = response.json()
# print(data["results"].keys())

# data = response.json()
# print("Hostname :", data["results"]["hostname"])
# print("Model    :", data["results"]["model"])
# print("Log_Disk_Status    :", data["results"]["log_disk_status"])
# print("Model_Number    :", data["results"]["model_number"])
# print("Status    :", data["status"])
# print("Serial   :", data["serial"])
# print("Version  :", data["version"])

print(response.json())