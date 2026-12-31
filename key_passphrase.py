"""Passphrase that protects the RSA private keys on disk.

Read from the environment so it never lives in the source tree. Generate one with:

    export KEY_PASSPHRASE="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
"""

import os


def key_passphrase() -> bytes:
    value = os.environ.get("KEY_PASSPHRASE")
    if not value:
        raise RuntimeError(
            "KEY_PASSPHRASE is not set. Export a passphrase before running:\n"
            "    export KEY_PASSPHRASE=\"$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')\""
        )
    return value.encode()
