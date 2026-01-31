import secrets
import string

token = "".join(
        secrets.choice(string.ascii_letters + string.digits + string.punctuation) 
        for _ in range (20))
print(token)