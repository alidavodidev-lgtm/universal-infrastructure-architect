# Security and Cryptography

Select established defensive controls and state the threat, trust boundary, and key lifecycle.

## Candidate starting points

- [TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446) covers authenticated channel encryption protocol.
- [ChaCha20-Poly1305](https://www.rfc-editor.org/rfc/rfc8439) covers authenticated encryption construction.
- [Argon2id](https://www.rfc-editor.org/rfc/rfc9106) covers password hashing configuration family.
- [HKDF](https://www.rfc-editor.org/rfc/rfc5869) covers extract-and-expand key derivation.
- [HashiCorp Vault](https://developer.hashicorp.com/vault) covers secrets and key lifecycle management.
- [SOPS](https://github.com/getsops/sops) covers structured secrets file encryption.
- [Sigstore](https://www.sigstore.dev/) covers artifact signature and verification ecosystem.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) covers application security verification requirements.

## Acceptance evidence

Validate permissions, rotation, integrity, recovery, isolation, and credential handling. Confirm version, license, deployments, and measured capacity from current sources when applicable.
