first_name = input("Enter Your First Name:")
last_name = input("Enter Your Last Name:")
domain = input("Enter Your Domain:")

email = first_name + last_name + "@" + domain 

subject = input("Enter Your Subject:")
body = input("Enter Your Message:")

print(f"First Name:{first_name}")
print(f"Last Name:{last_name}")
print(f"Domain:{domain}")
print()
print(f"To:{email}")
print(f"Subject:{subject}")
print()
print(f"Body:{body}")
print(f"Regards,")
print(f"{first_name}{last_name}")