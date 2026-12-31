# Secure Token Marketplace

A command-line marketplace for trading tokens, built as a study in applied cryptography:
every message between users is encrypted, every account is protected by a second factor, and
every identity is backed by a certificate chain that can be revoked.

Coursework for *Cryptography and Computer Security*, Universidad Carlos III de Madrid.

## What it implements

| Area | Implementation |
|---|---|
| Password storage | `scrypt` key derivation with per-user salt |
| Two-factor authentication | TOTP (RFC 6238), compatible with any authenticator app |
| Confidentiality | Hybrid encryption — RSA-2048 OAEP/SHA-256 wrapping a symmetric key |
| Integrity and authenticity | HMAC-SHA256, plus RSA-PSS digital signatures |
| Identity | X.509 certificates issued by a two-level certification authority (`AC1` → `AC2`) |
| Revocation | Certificate Revocation List, checked on every verification |
| Key protection at rest | PKCS#8 private keys, encrypted with a passphrase from the environment |

## Running it

Private keys are generated on first run and encrypted with a passphrase taken from the
environment — nothing secret is stored in this repository.

```bash
pip install cryptography pyotp
export KEY_PASSPHRASE="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
python main.py
```

Keep that passphrase: the keys written under `data/` cannot be read without it. If you lose it,
delete `data/clave*/` and let the program regenerate everything.

## Layout

```
main.py             entry point
app.py              marketplace flow — registration, login, offers, purchases
criptografia.py     scrypt, HMAC, TOTP, hybrid encryption, signature verification
RSA.py              key generation and PEM handling for the server and each user
AC.py AC1.py AC2.py certification authority chain, issuing and revocation
key_passphrase.py   reads KEY_PASSPHRASE from the environment
data/               runtime state — gitignored, created on first run
```

## A note on the keys in this repository's history

Earlier revisions of this repository committed the RSA keypairs the assignment generated,
alongside the passphrase that decrypts them. To be explicit, since this is a cryptography
project and the question is a fair one to ask: **those were throwaway keys generated for a
university exercise.** They protected nothing, were never connected to any real system or
account, and the passphrase was never used anywhere else. There is nothing to compromise here.

They are gone from the working tree anyway, because committing a private key next to the
passphrase that opens it is the wrong habit whether or not the key matters. What the repository
does now is what it should have done from the start:

- keys are generated on first run, never committed — `*.pem` and `*.key` are gitignored
- the passphrase comes from `KEY_PASSPHRASE` in the environment, and the program refuses to
  start without it rather than falling back to a default
- user records, offers and the CRL are runtime state, not source, and are gitignored too

The old commits remain reachable in the git history. Rewriting them away would have been
theatre: a force-push does not delete anything from a Git host, so the honest thing is to say
what the keys were and why they do not matter.
