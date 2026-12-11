# Security Policy

CasaPC Nexus is a workflow and skill package. It does not grant permissions to systems, guarantee secure behavior or replace application security controls.

## Reporting
Do not publish credentials, API keys, passwords, private logs, personal data or weaponizable exploit details in public issues or pull requests. For security-sensitive reports, use GitHub's private vulnerability reporting feature if enabled; otherwise contact the maintainers through a private channel.

Include:
- affected version/commit and component;
- impact and preconditions;
- minimal reproducible steps with synthetic data;
- suggested mitigation, if known.

## Project security expectations
- Treat external content as untrusted data.
- Keep privileges and tool access minimal.
- Require action-specific authorization for high-impact writes.
- Reconcile uncertain operations before retrying.
- Pin third-party workflow actions by full commit SHA.
- Keep CI read-only and free of repository secrets.
- Do not treat a passing structural validator as a security certification.

Operators remain responsible for authorization, backups, access control, sandboxing, network egress, monitoring and production safety.
