import json
import os
from pathlib import Path

class SessionManager:
    """
    Handles persistence of login attempts and cookie storage.
    """

    def __init__(self):
        self.success_file = Path("data/success_accounts.json")
        self.fail_file = Path("data/fail_accounts.json")
        self.cookie_file = Path("temp_cookie.json")

        # Ensure JSON files exist
        for f in (self.success_file, self.fail_file):
            if not f.exists():
                f.write_text("[]")

    def _append_json(self, file_path, record):
        data = json.loads(file_path.read_text())
        data.append(record)
        file_path.write_text(json.dumps(data, indent=2))

    def record_attempt(self, uid, pwd, success):
        record = {"uid": uid, "pwd": pwd, "success": success}
        if success:
            self._append_json(self.success_file, record)
        else:
            self._append_json(self.fail_file, record)

    def load_cookies(self):
        if self.cookie_file.exists():
            return json.loads(self.cookie_file.read_text())
        return {}

    def save_cookies(self, cookies):
        self.cookie_file.write_text(json.dumps(cookies, indent=2))
