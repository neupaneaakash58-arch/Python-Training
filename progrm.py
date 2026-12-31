#Email Formatter and validator
email=input('Enter your email address')
print("Original Email is:",email)
email=email.lower()
email=email.strip()
email=email.replace('@gmail.com','@student.com')
print(f'Modified Email:{email}')


