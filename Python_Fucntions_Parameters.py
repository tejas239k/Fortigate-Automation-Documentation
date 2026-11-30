# def check_firewall():
#     print("Checking FGT-HQ")
# check_firewall()


# def greet(name):
#     print(f"Hello {name}")
# greet("Lisa")

# def checking_firewall(hostname):
#     print(f"The hostname is {hostname}")
# checking_firewall("FGT-HQ")

# def checking_firewall_details(hostname, cpu):
#     print(f"Hostname is {hostname} and CPU usage is {cpu}")
# checking_firewall_details("FGT-HQ",92)


# def check_firewall(hostname, cpu, memory):

#     print(f"Checking {hostname}")

#     if cpu > 90:
#         print("CPU CRITICAL")
#     else:
#         print("CPU HEALTHY")

#     if memory > 80:
#         print("MEMORY CRITICAL")
#     else:
#         print("MEMORY HEALTHY")
# check_firewall("BOOTCAMP", 82, 54)

# def get_status():

#     return "HEALTHY"

# result = get_status()
# print(result)

# def check_firewall(cpu):
#     if cpu > 80:
#         return "CRITICAL"
#     else:
#         return "HEALTHY"

# result = check_firewall(55)
# # print(result)
# if result == "CRITICAL":
#     print("Send Mail!!")
# else:
#     print("Relax..")


# def check_firewall(hostname,cpu):
#     if cpu > 80:
#         return f"{hostname} CRITICAL"
#     else:
#         return f"{hostname} HEALTHY"
# status = check_firewall("FGT-LAB",53)
# print(status)

# def get_firewall_health(cpu):
#     if cpu > 80:
#         return "CRITICAL"
#     return "HEALTHY"

# health = get_firewall_health(86)

# if health == "CRITICAL":
#     print("Create Incident Ticket!!")

# if health == "HEALTHY":
#     print("No Action Needed.")


def get_health(cpu):

    if cpu > 90:
        return "CRITICAL"

    return "HEALTHY"


firewalls = [
    {
        "hostname": "FGT-HQ",
        "cpu": 95
    },
    {
        "hostname": "FGT-BRANCH",
        "cpu": 45
    }
]

for firewall in firewalls:

    status = get_health(
        firewall["cpu"]
    )

    print(
        f"{firewall['hostname']} : {status}"
    )
