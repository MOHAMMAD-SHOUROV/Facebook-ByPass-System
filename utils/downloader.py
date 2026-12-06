import os
import json

DATA_DIR = "data"

def save_results(success_data, fail_data):
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    with open(f"{DATA_DIR}/success_accounts.json", "w") as f:
        json.dump(success_data, f, indent=4)
        
    with open(f"{DATA_DIR}/fail_accounts.json", "w") as f:
        json.dump(fail_data, f, indent=4)
        
    print("[+] Data saved to 'data' folder.")
