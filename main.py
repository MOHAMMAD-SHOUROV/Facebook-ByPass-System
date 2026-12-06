"""
Demo script for Facebook‑ByPass‑System.

- Uses default UID/PASS if user presses Enter.
- Logs all attempts to data/*.json.
- Shows a simple menu after successful login.
"""

import sys
from core.facebook_api import FacebookAPI
from core.session_manager import SessionManager
from utils.logger import get_logger
from config import DEFAULT_UID, DEFAULT_PASS

def get_credentials():
    """Prompt user for UID/PASS; fall back to defaults."""
    uid = input("[Alihsan Shourov] Enter UID: ").strip()
    if not uid:
        uid = DEFAULT_UID
        print(f"  → Using default UID: {uid}")

    pwd = input("[Alihsan Shourov] Enter Password: ").strip()
    if not pwd:
        pwd = DEFAULT_PASS
        print(f"  → Using default Pass: {pwd}")

    return uid, pwd

def main():
    logger = get_logger()
    sm = SessionManager()
    api = FacebookAPI(sm)

    uid, pwd = get_credentials()

    logger.info(f"Attempting login for UID: {uid}")
    success = api.login(uid, pwd)

    if success:
        logger.info("✅ Login successful!")
        # Simple menu
        while True:
            print("\n--- মেনু ---")
            print("1. সফল অ্যাকাউন্ট দেখুন")
            print("2. ব্যর্থ অ্যাকাউন্ট দেখুন")
            print("q. বের হওয়া")
            choice = input("পছন্দ: ").strip().lower()

            if choice == "1":
                with open("data/success_accounts.json") as f:
                    print("\nসফল অ্যাকাউন্টসমূহ:")
                    print(f.read())
            elif choice == "2":
                with open("data/fail_accounts.json") as f:
                    print("\nব্যর্থ অ্যাকাউন্টসমূহ:")
                    print(f.read())
            elif choice == "q":
                print("বিদায়!")
                break
            else:
                print("অবৈধ অপশন।")
    else:
        logger.error("❌ Login failed.")

if __name__ == "__main__":
    main()
