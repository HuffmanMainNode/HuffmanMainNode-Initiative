# Security Threat Model

## Assets
- GitHub account and repository integrity.
- Creator and any treasury wallets.
- Token configuration and authority keys, if a token is deployed.
- Public links, metadata, release artifacts, and contributor accounts.
- Private planning materials and non-public operational information.

## Threat actors and failure modes
- Phishing, impersonation, fake support, and recovery scams.
- Compromised GitHub, email, device, or wallet credentials.
- Malicious dependency, workflow, release artifact, or contributor change.
- Incorrect token configuration or undisclosed privileged authority.
- Fake token contracts and misleading trading links.
- Accidental publication of secrets or private data.
- Single-person operational failure or loss of recovery access.

## Controls
- Strong unique authentication and hardware security keys where available.
- Least-privilege collaborator access and review of access changes.
- Review workflows, dependencies, releases, and unexpected commits.
- Separate wallets by role; use multisig for material treasury funds if established.
- Verify official links and on-chain data from primary sources.
- Secret scanning and immediate rotation/revocation after exposure.
- Written incident contacts and evidence-preservation process.

## Residual risk
These controls reduce risk but do not guarantee account, software, wallet, token, or platform security. No audit is claimed by this document.
