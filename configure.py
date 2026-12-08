"""Interactive local setup without putting credentials in shell history."""
from getpass import getpass
import os

from server import CREDENTIALS_FILE, login

def main():
    if not CREDENTIALS_FILE.exists():
        username = input("iPasen username: ").strip()
        password = getpass("iPasen password: ")
        if not username or not password or any(c in username + password for c in "\r\n"):
            raise SystemExit("Invalid credentials")
        CREDENTIALS_FILE.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(CREDENTIALS_FILE, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(f"IPASEN_USER={username}\nIPASEN_PASSWORD={password}\n")
    result = login()
    if result.get("two_factor_required"):
        print("2FA challenge sent to:", result.get("sent_to"))
        result = login(code=getpass("2FA code: ").strip(), trust_device=True)
    if not result.get("ok"):
        raise SystemExit("Login not completed")
    print("Login successful")

if __name__ == "__main__":
    main()
