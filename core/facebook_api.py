import json
import os
import requests
from .session_manager import SessionManager

class FacebookAPI:
    """
    A minimal wrapper around the Facebook login endpoint.
    For demo purposes – it does *not* actually contact Facebook.
    """

    def __init__(self, session_manager: SessionManager):
        self.sm = session_manager
        self.base_url = "https://mbasic.facebook.com"

    def login(self, uid: str, pwd: str) -> bool:
        """
        Simulate a login attempt.
        Returns True on success, False on failure.
        """
        # In a real scenario you would POST to self.base_url + "/login.php"
        # Here we simply pretend the credentials are always correct.
        # You can replace this logic with actual requests if you wish.
        success = True

        # Log the attempt
        self.sm.record_attempt(uid, pwd, success)
        return success
