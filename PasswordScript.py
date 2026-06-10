import hashlib, requests, getpass

#  Check if the password has been exposed in a data breach using the k-anonymity model
def is_pwned(password):
   # hash password and split into prefix and suffix
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
   #  query API with prefix and check if suffix in response
    res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    return suffix in (line.split(":")[0] for line in res.text.splitlines())

Username = input("Enter your name (if you are comfortable sharing it) to ensure your passwords are secure. \n if you are not, enter 'NO': ")
if Username.lower() == 'no':
   Username = ""



def check_password_strength(password):
     special_chars = set("!@#$%^&*()_+-=[]{}|;:,.<>?/~`")
   #   Is it pwned?
     if is_pwned(password):
        return "Your password is a common password and weak!"
   #   Check for only letters
     if password.isalpha():
        return "Your password is weak because it only contains letters. Please include numbers and special characters."
   #   Check for only numbers
     if password.isdigit():
        return "Your password is weak because it only contains numbers. Please include letters and special characters."
   #   Check length
     if len(password) < 16:
        return "Your password is weak because it is too short. Please use at least 16 characters. \n Refer to this NIST guideline for more information: https://pages.nist.gov/800-63-4/sp800-63b.html#appA "
   #   Check for special characters
     if not any(char in special_chars for char in password):
        return "Your password is weak because it does not contain any special characters. Please include at least one."
   #   Check if name is in password
     if Username and Username.lower() in password.lower():
        return "Your password is weak because it contains your name. Please choose a different one."
     return "Your password is strong. Good job!"

while True:
   User_password = getpass.getpass("Enter the password you plan to use: ")
   result = check_password_strength(User_password)
   User_password = None
   print(result)
   if result == "Your password is strong. Good job!":
      break