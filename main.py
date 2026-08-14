import bcrypt

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed.decode()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode(),
        hashed_password.encode()
    )

password = "123456"

hashed_password = hash_password(password)
print(hashed_password)
print(verify_password("1234", hashed_password))
print(verify_password("123456", hashed_password))