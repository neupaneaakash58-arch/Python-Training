name=input('Enter your first name')
year=input('Enter your birthyear')
name=name.strip()
name=name.upper()
name=name[0:3:1]
year=year[-2:]
print(f"Generated Password : {name}@{year}")