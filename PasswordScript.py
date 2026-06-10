import hashlib, requests, getpass

def is_pwned(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    return suffix in (line.split(":")[0] for line in res.text.splitlines())

Username = input("Enter your name (if you are comfortable sharing it) to ensure your passwords are secure. \n if you are not, enter 'NO': ")
if Username.lower() == 'no':
   Username = ""



def check_password_strength(password):
     if is_pwned(password):
        return "Your password is a common password and weak!"
     if password.isalpha():
        return "Your password is weak because it only contains letters. Please include numbers and special characters."
     if password.isdigit():
        return "Your password is weak because it only contains numbers. Please include letters and special characters."
     if len(password) < 10:
        return "Your password is weak because it is too short. Please use at least 10 characters."
     if password.lower() == Username.lower():
        return "Your password is weak because it is the same as your name. Please choose a different one."
     return "Your password is strong. Good job!"

while True:
   User_password = getpass.getpass("Enter the password you plan to use: ")
   result = check_password_strength(User_password)
   User_password = None
   print(result)
   if result == "Your password is strong. Good job!":
      break