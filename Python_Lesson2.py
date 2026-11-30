fortigates = [
    {
        "hostname" : "FGT-LAB-1",
        "Model" : "60F",
        "Version" : "7.6.6v"
    },
    {
        "hostname" : "FGT-LAB-2",
        "Model" : "60F",
        "Version" : "7.6.6v"
    }
]
for fortigate in fortigates:
    print(f"Hostname: {fortigate['hostname']}")
    print(f"Model: {fortigate['Model']}")
    print(f"Version: {fortigate['Version']}")
    print("----"*10)