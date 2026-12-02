# Security

Dayspring is built so that personal data never leaves the owner's Mac: every model runs locally, nothing is sent to a
cloud AI, and passwords stay in the macOS Keychain.

This public repository is exported from a private one by a release pipeline that publishes only allowlisted files,
starts every public history clean, and stops on any finding from two secret scanners (gitleaks and TruffleHog), a
personal-data rule list, a local AI review and a review by eye. GitHub secret scanning and push protection check it
again.

To report a security problem, please open a private security advisory on this repository
(Security → Report a vulnerability) rather than a public issue.
