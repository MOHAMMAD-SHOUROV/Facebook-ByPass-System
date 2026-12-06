import os
import sys
import json
from core.facebook_api import FacebookAPI
from utils.logger import setup_logger
from utils.downloader import save_results

# Branding Constant (Alihsan Shourov)
BRAND_NAME = "Alihsan Shourov"
VERSION = "1.1"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    clear_screen()
    print(f"""
    =========================================
       {BRAND_NAME} Facebook System v{VERSION}
    =========================================
    """)

def get_input(prompt):
    return input(f"[{BRAND_NAME}] {prompt}")

def main_menu():
    while True:
        print_banner()
        print("1. Login & Get Cookie (Single ID)")
        print("2. Change Password (Single ID - Ask New Pass)")
        print("3. Add/Remove Email/Phone (Single ID)")
        print("4. Bulk Process (Multiple IDs - Cookie/Pass)")
        print("5. Download Results")
        print("6. Exit")
        
        choice = get_input("Enter your choice: ")
        
        if choice == '1':
            single_login_cookie()
        elif choice == '2':
            single_change_pass()
        elif choice == '3':
            single_manage_contact()
        elif choice == '4':
            bulk_process()
        elif choice == '5':
            download_results()
        elif choice == '6':
            print(f"Exiting {BRAND_NAME} System...")
            sys.exit(0)
        else:
            print("Invalid Choice!")

def single_login_cookie():
    clear_screen()
    print("--- Login & Cookie Grabber ---")
    uid = get_input("Enter UID: ")
    password = get_input("Enter Password: ")
    
    fb = FacebookAPI()
    success, cookies = fb.login(uid, password)
    
    if success:
        print(f"[+] Success! Cookie: {cookies}")
        with open("temp_cookie.json", "w") as f:
            json.dump({"uid": uid, "cookie": str(cookies)}, f)
    else:
        print("[-] Login Failed.")

def single_change_pass():
    clear_screen()
    print("--- Password Changer ---")
    uid = get_input("Enter UID: ")
    password = get_input("Enter Current Password: ")
    
    # NEW OPTION: Ask for New Password
    new_password = get_input("Enter New Password: ")
    
    fb = FacebookAPI()
    fb.login(uid, password)
    if fb.is_logged_in:
        fb.change_password(new_password)

def single_manage_contact():
    clear_screen()
    print("--- Contact Info Manager ---")
    uid = get_input("Enter UID: ")
    password = get_input("Enter Password: ")
    action = input("Add (A) or Remove (R)? ").lower()
    info_type = input("Email (E) or Phone (P)? ").lower()
    value = get_input(f"Enter {info_type}: ")
    
    fb = FacebookAPI()
    fb.login(uid, password)
    if fb.is_logged_in:
        fb.manage_contact_info(action, info_type, value)

def bulk_process():
    clear_screen()
    print("--- Bulk Processor ---")
    print("Enter IDs (UID:PASS), type 'done' when finished:")
    
    ids_data = []
    while True:
        line = get_input("ID: ")
        if line.lower() == 'done':
            break
        if ':' in line:
            uid, pwd = line.split(':', 1)
            # Default new password for bulk, can be overridden later if needed
            ids_data.append({'uid': uid, 'password': pwd, 'new_password': 'NewBulkPass123!'}) 
    
    print("\nChoose Operation:")
    print("1. Get Cookie")
    print("2. Change Password")
    op_choice = input("Enter 1 or 2: ")
    
    operation = 'cookie' if op_choice == '1' else 'change_pass'
    
    results = []
    fb = FacebookAPI()
    for item in ids_data:
        fb_sm = FacebookAPI() 
        success, _ = fb_sm.login(item['uid'], item['password'])
        
        if success:
            if operation == 'cookie':
                results.append({'uid': item['uid'], 'status': 'Success', 'data': fb_sm.get_cookie_string()})
            elif operation == 'change_pass':
                new_pwd = item.get('new_password', 'NewBulkPass123!')
                print(f"Changing password for {item['uid']} to {new_pwd}...")
                res = fb_sm.change_password(new_pwd)
                results.append({'uid': item['uid'], 'status': 'Success' if res else 'Fail'})
        else:
            results.append({'uid': item['uid'], 'status': 'Fail'})

    save_results(results, [])
    print("[+] Bulk Process Finished. Check data folder.")

def download_results():
    clear_screen()
    print("--- Download Results ---")
    if os.path.exists("data"):
        print("Files in 'data' folder:")
        for f in os.listdir("data"):
            print(f"  - {f}")
        print("\nYou can copy the 'data' folder to your device.")
    else:
        print("No data found yet.")

if __name__ == "__main__":
    if BRAND_NAME != "Alihsan Shourov":
        sys.exit("Branding Error!")
        
    main_menu()
