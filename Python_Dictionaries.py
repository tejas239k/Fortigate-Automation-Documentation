engineer = {
    "name" : "Zafi",
    "Department" : "Network_Security",
    "Location" : "BKC"
}
# print(engineer["name"])

firewall = {
    "Model" : "200G",
    "Version" : "7.6.6",
    "Location" : "Ludhiana"
}
# print(firewall["Version"])

firewalls = [
    {
        "hostname" : "FGT-1",
        "ip" : "192.168.1.10"
    },
    {
        "hostname" : "FGT-2",
        "ip" : "192.168.1.20"
    }
]

for firewall in firewalls:
    print(firewall["hostname"])

