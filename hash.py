import hmac
import hashlib
import base64

def compute_secret_hash(username, client_id, client_secret):
    message = username + client_id
    dig = hmac.new(
        client_secret.encode('utf-8'),
        msg=message.encode('utf-8'),
        digestmod=hashlib.sha256
    ).digest()
    return base64.b64encode(dig).decode()

# Example usage:
username = "student1@example.com"
client_id = ""
client_secret = ""

print(compute_secret_hash(username, client_id, client_secret))
