Firewalls = [
    "10.10.10.1", #0 or #-3
    "10.10.10.2", #1 or #-2
    "10.10.10.3"  #2 or #-1
]
Firewalls.append("10.10.10.4")
# print(Firewalls)
# print(Firewalls[0])
# print(Firewalls[1])
# print(Firewalls[2])

for firewall in Firewalls:
    print(f"Connecting to {firewall}")
