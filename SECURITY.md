# Security

This is a portfolio project that works on **synthetic data only**. It is not a production system and has no real users.

## Please do not post real health data

Never put real health, insurance or personal information, API keys, or tokens in an issue, pull request, or discussion. If you posted a real key by accident, delete it in the console of the provider that issued it first, then tell me.

## Reporting a vulnerability

Use GitHub's private vulnerability reporting (Security tab, "Report a vulnerability") if it is available on this repository. If it is not, open an issue titled "Security" **without technical details**, and I will arrange a private channel.

## Scope

In scope: the privacy and safety claims in `docs/privacy.md` and `docs/stateless.md` (for example, a way to make the app send identifiers to a model, write documents to disk, or skip the consent step).
Out of scope: issues in third-party libraries (report those upstream), and anything that needs real patient data to demonstrate.

## Known dependency advisories

Checked 2026-12-30.

- **Pillow, Dependabot alert 31 (moderate), GHSA-rr9w-vmjp-9cg9.** In Pillow 13.0.0 and earlier, the `ImageMath` integer divide and modulo operators can crash a process when given a crafted TIFF. Pillow is a transitive dependency of Streamlit and is locked at 13.0.0, which is the newest release on PyPI, so no fixed version exists yet. This project does not import Pillow or call `ImageMath`, and the effect would be a crash, not a data leak. That is the author's assessment, not a guarantee that no path through Streamlit reaches the function. The lock file will be bumped when a fixed release ships.
