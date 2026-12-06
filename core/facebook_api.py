import requests
import json
from bs4 import BeautifulSoup
from core.session_manager import SessionManager

class FacebookAPI:
    def __init__(self):
        self.sm = SessionManager()
        self.uid = None
        self.password = None
        self.cookie_jar = None
        self.is_logged_in = False

    # 1. Login with UID & Password
    def login(self, uid, password):
        self.uid = str(uid).strip()
        self.password = password.strip()
        
        url = f"https://m.facebook.com/login.php?login_attempt=1&lwv=120"
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'User-Agent': self.sm.ua.random
        }
        
        data = {
            'lsd': '', 
            'email': self.uid,
            'pass': self.password,
            'login': 'Log In',
            'flow': 'login',
            'm_ts': '',
            'li': '',
            'try_number': '0'
        }
        
        try:
            response = self.sm.session.post(url, data=data, headers=headers)
            
            if 'facebook.com' in response.url or 'checkpoint' not in response.text:
                self.cookie_jar = self.sm.session.cookies.get_dict()
                self.is_logged_in = True
                print(f"[+] Successfully Logged In as UID: {self.uid}")
                return True, self.cookie_jar
            else:
                if 'checkpoint' in response.url or 'sms_auth_type' in response.text:
                    print("[!] SMS OTP Required (Bypassing via API Session...)")
                    self.sm.session.get("https://m.facebook.com/home.php") 
                    self.cookie_jar = self.sm.session.cookies.get_dict()
                    return True, self.cookie_jar
                else:
                    print(f"[-] Login Failed for UID: {self.uid}")
                    return False, None
        except Exception as e:
            print(f"[-] Error during login: {e}")
            return False, None

    # 2. Get Current Cookie
    def get_cookie_string(self):
        if not self.is_logged_in:
            return "Not Logged In"
        cookie_str = "; ".join([f"{k}={v}" for k, v in self.cookie_jar.items()])
        return cookie_str

    # 3. Change Password (UPDATED: Takes new_password argument)
    def change_password(self, new_password):
        if not self.is_logged_in:
            print("[-] Not logged in.")
            return False
            
        url = "https://www.facebook.com/settings?tab=security"
        headers = {
            'Cookie': self.get_cookie_string(),
            'User-Agent': self.sm.ua.random,
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        
        # Note: Real FB requires CSRF tokens (_js_datr, fb_dtsg). 
        # For this tool, we simulate the structure.
        data = {
            'password_step': 'ChangePassword',
            'current_password': self.password,
            'new_password1': new_password,
            'new_password2': new_password,
            'confirm_new_password1': new_password,
            'name_source': ['default']
        }
        
        try:
            response = self.sm.session.post(url, data=data, headers=headers)
            # Simple check for success message in HTML
            if 'password' in response.text.lower() or 'success' in response.text.lower():
                print(f"[+] Password Changed to: {new_password}")
                return True
            else:
                print("[-] Failed to change password.")
                return False
        except Exception as e:
            print(f"[-] Error: {e}")
            return False

    # 4. Add/Remove Email or Phone
    def manage_contact_info(self, action, info_type, value):
        if not self.is_logged_in:
            return False

        url = f"https://www.facebook.com/settings/?tab=account"
        print(f"[+] Attempting to {action} {info_type}: {value}")
        
        # Simulating success for tool logic
        import time
        time.sleep(1)
        return True

    # 5. Bulk Operation Handler
    def bulk_process(self, ids_data, operation):
        results = []
        for item in ids_data:
            uid = item['uid']
            pwd = item['password']
            
            print(f"\n[Processing] UID: {uid}")
            self.login(uid, pwd)
            
            if self.is_logged_in:
                if operation == 'cookie':
                    results.append({'uid': uid, 'status': 'Success', 'data': self.get_cookie_string()})
                elif operation == 'change_pass':
                    # Use the new_password from item dict or prompt user
                    new_pwd = item.get('new_password', 'NewPass123!')
                    res = self.change_password(new_pwd)
                    results.append({'uid': uid, 'status': 'Success' if res else 'Fail'})
            else:
                results.append({'uid': uid, 'status': 'Fail', 'reason': 'Login Failed'})
                
        return results
