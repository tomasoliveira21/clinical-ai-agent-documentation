"""Credential checking for the closed beta on the loopback server."""

from collections import deque
from getpass import getpass
from hashlib import pbkdf2_hmac
from hmac import compare_digest
import os
import re
import secrets
from threading import Lock
from time import monotonic

BETA_COOKIE = "clinical_beta"
SESSION_LIFETIME = 8 * 60 * 60
ATTEMPT_WINDOW = 60
ATTEMPT_LIMIT = 8
MIN_PASSWORD_LENGTH = 8


class BetaAccess:
    def __init__(self, email, password):
        self.email = email.strip().lower()
        if len(self.email) > 254 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", self.email):
            raise ValueError("Indique um e-mail válido para a conta da beta.")
        if not MIN_PASSWORD_LENGTH <= len(password) <= 256:
            raise ValueError(f"A palavra-passe deve ter entre {MIN_PASSWORD_LENGTH} e 256 caracteres.")
        self.salt = secrets.token_bytes(16)
        self.password_hash = self.hash_password(password)
        self.attempts = deque()
        self.lock = Lock()

    def hash_password(self, password):
        return pbkdf2_hmac("sha256", password.encode(), self.salt, 600_000)

    def verify(self, email, password):
        with self.lock:
            now = monotonic()
            while self.attempts and now - self.attempts[0] >= ATTEMPT_WINDOW:
                self.attempts.popleft()
            if len(self.attempts) >= ATTEMPT_LIMIT:
                return 429
            self.attempts.append(now)
        if len(email) > 254 or not 1 <= len(password) <= 256:
            return 401
        valid_password = compare_digest(self.password_hash, self.hash_password(password))
        valid_email = compare_digest(self.email.encode(), email.strip().lower().encode())
        if valid_email and valid_password:
            with self.lock:
                self.attempts.clear()
            return 200
        return 401


def local_account():
    email = os.environ.pop("CLINICAL_BETA_EMAIL", None)
    password = os.environ.pop("CLINICAL_BETA_PASSWORD", None)
    if email is None:
        email = input("E-mail da conta beta: ")
    if password is None:
        password = getpass(f"Palavra-passe da conta beta (mínimo {MIN_PASSWORD_LENGTH} caracteres): ")
    return BetaAccess(email, password)
