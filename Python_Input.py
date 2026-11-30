# name = input("Enter name: ")
# print(name)

# age = int(input("Enter your age: "))
# print(age + 100)

# age = int(input("Enter your age: "))

# if age > 18:
#     print("You're allowed")
# else:
#     print("Access Denied")

device = input("Enter your device name: ")
cpu = int(input("Enter the cpu usage: "))

print("Firewall Health Report")
print("----------------------")
print(" ")

print(f"The device is {device}")
print(f"The CPU usage is {cpu}%")

if cpu > 90:
    print("Alert!! High CPU Usage")
else:
    print("Normal CPU Usage")
print("Report Done!!")
print("-------------")