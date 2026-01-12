import hashlib

#autentifikacija korisnika (prijava)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()