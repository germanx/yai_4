import os

print("Hello from Docker!")
print(f"environment variable 'INTERNAL' is {os.getenv('INTERNAL')}")

with open("build-info.txt") as f:
    print(f.read())
    