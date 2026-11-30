# try:
#     print(10 / 0)

# except:
#     print("Something went wrong")

# try:

#     print(10 / 0)

# except Exception as error:

#     print(error)

# def check_firewall(hostname, cpu):
#     try:
#         if cpu > 90:
#             return "CRITICAL"
#         return "HEALTHY"

#     except Exception as error:
#         return f"ERROR: {error}"

# status = check_firewall("FGT-HQ", 93)

# print(status)

def get_health(cpu):

    try:

        if cpu > 90:
            return "CRITICAL"

        return "HEALTHY"

    except Exception:

        return "ERROR"


firewalls = [
    {
        "hostname": "FGT-HQ",
        "cpu": 95
    },
    {
        "hostname": "FGT-BRANCH",
        "cpu": 45
    },
    {
        "hostname": "FGT-DR",
        "cpu": 92
    }
]


for firewall in firewalls:

    status = get_health(
        firewall["cpu"]
    )

    print(
        f"{firewall['hostname']} : {status}"
    )