name=input('Enter your full name')
print(f"Original name:{name}")
name=name.strip()
name=name.lower()
name=name.replace(" ","_")
print(f"Generated Username: {name}")

