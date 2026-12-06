import os
import sys
import json
from core.facebook_api import FacebookAPI
from utils.logger import setup_logger
from utils.downloader import save_results
from colorama import Fore, Style, init
import pyfiglet

# Initialize Colorama
init(autoreset=True)

# Branding Constant (Alihsan Shourov - Hardcoded)
BRAND_NAME = "Alihsan Shourov"
VERSION = "2.0"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    clear_screen()
    # ASCII Art Banner
    banner = pyfiglet.figlet_format("FB Hacking System", font="slant")
    print(Fore.CYAN + banner)
    print(Fore.YELLOW + f"Author: {BRAND_NAME} | Version: {VERSION}")
    print(Style.RESET_ALL + "="*50)

def get_input(prompt):
    return input(f"{Fore.GREEN}[{BRAND_NAME}] {prompt}{Style.RESET_ALL}")

def main_menu():
    while True:
        print_banner()
        print(f"{Fore.WHITE}1. Login & Get Cookie (Single ID)")
        print(f"{Fore.WHITE}2. Change Password (Single ID)")
        print(f"{Fore.WHITE}3. Add/Remove Email/Phone (Single ID - With OTP)")
        print(f"{Fore.WHITE}4. Bulk Process (Multiple IDs - Cookie/Pass)")
        print(f"{Fore.WHITE}5. Download Results")
        print(f"{Fore.WHITE}6. Exit")
        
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
            print(f"{Fore.RED}Exiting {BRAND_NAME} System...{Style.RESET_ALL}")
            sys.exit(0)
        else:
            print(f"{Fore.RED}Invalid Choice!{Style.RESET_ALL}")

def single_login_cookie():
    clear_screen()
    print(f"{Fore.CYAN}--- Login & Cookie Grabber ---{Style.RESET_ALL}")
    uid = get_input("Enter UID: ")
    password = get_input("Enter Password: ")
    
    fb = FacebookAPI()
    success, cookies = fb.login(uid, password)
    
    if success:
        print(f"{Fore.GREEN}[+] Success! Cookie Grabbed.{Style.RESET_ALL}")
        with open("temp_cookie.json", "w") as f:
            json.dump({"uid": uid, "cookie": str(cookies)}, f)
    else:
        print(f"{Fore.RED}[-] Login Failed.{Style.RESET_ALL}")

def single_change_pass():
    clear_screen()
    print(f"{Fore.CYAN}--- Password Changer ---{Style.RESET_ALL}")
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
    print(f"{Fore.CYAN}--- Contact Info Manager ---{Style.RESET_ALL}")
    uid = get_input("Enter UID: ")
    password = get_input("Enter Password: ")
    
    print("\nSelect Action:")
    print("1. Add Email")
    print("2. Remove Email")
    print("3. Add Phone")
    print("4. Remove Phone")
    
    action_choice = input(f"{Fore.GREEN}Choose (1-4): {Style.RESET_ALL}")
    
    action_map = {'1': ('add', 'email'), '2': ('remove', 'email'), '3': ('add', 'phone'), '4': ('remove', 'phone')}
    
    if action_choice in action_map:
        action, info_type = action_map[action_choice]
        value = get_input(f"Enter {info_type}: ")
        
        fb = FacebookAPI()
        fb.login(uid, password)
        if fb.is_logged_in:
            fb.manage_contact_info(action, info_type, value)
    else:
        print("Invalid Choice")

def bulk_process():
    clear_screen()
    print(f"{Fore.CYAN}--- Bulk Processor ---{Style.RESET_ALL}")
    print("Enter IDs (UID:PASS), type 'done' when finished:")
    
    ids_data = []
    while True:
        line = get_input("ID: ")
        if line.lower() == 'done':
            break
        if ':' in line:
            uid, pwd = line.split(':', 1)
            # Default new password for bulk
            ids_data.append({'uid': uid, 'password': pwd, 'new_password': 'NewBulkPass123!'}) 
    
    print("\nChoose Operation:")
    print("1. Get Cookie")
    print("2. Change Password")
    op_choice = input(f"{Fore.GREEN}Enter 1 or 2: {Style.RESET_ALL}")
    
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
                print(f"{Fore.YELLOW}Changing password for {item['uid']}...{Style.RESET_ALL}")
                res = fb_sm.change_password(new_pwd)
                results.append({'uid': item['uid'], 'status': 'Success' if res else 'Fail'})
        else:
            results.append({'uid': item['uid'], 'status': 'Fail'})

    save_results(results, [])
    print(f"{Fore.GREEN}[+] Bulk Process Finished. Check data folder.{Style.RESET_ALL}")

def download_results():
    clear_screen()
    print(f"{Fore.CYAN}--- Download Results ---{Style.RESET_ALL}")
    if os.path.exists("data"):
        print(f"{Fore.WHITE}Files in 'data' folder:{Style.RESET_ALL}")
        for f in os.listdir("data"):
            print(f"  - {f}")
        print(f"\n{Fore.GREEN}You can copy the 'data' folder to your device.{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}No data found yet.{Style.RESET_ALL}")

if __name__ == "__main__":
    # Lock Branding (Alihsan Shourov)
    if BRAND_NAME != "Alihsan Shourov":
        sys.exit("Branding Error!")
        
    main_menu()
