fortigates = [
    {
        "hostname" : "Mumbai",
        "ip" : "192.168.20.10",
        "status" : "UP"
    },
    {
        "hostname" : "Pune",
        "ip" : "192.168.20.20",
        "status" : "DOWN"
    }
]

def print_report():
    print("===========================")
    print("Firewall Inventory Report!!")
    print("===========================")

    for fortigate in fortigates:
        print(f"Hostname: {fortigate['hostname']}")
        print(f"IP: {fortigate['ip']}")
        print(f"Status: {fortigate['status']}")
        print(" ")
print_report()
print("===========================")
print("Report Complete!!")
print("===========================")