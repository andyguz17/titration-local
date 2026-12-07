---
name: git-identity-dev-worker3
description: dev-worker3 has no git user configured; commit with -c user.name/user.email of Andy instead of changing config
metadata:
  type: reference
---

On dev-worker3 (`/home/andres/Helios/titration`) `git commit` fails with "Author identity unknown". Commit with `git -c user.name="Andres Guzman" -c user.email=<his address as in git log> commit …` (the identity his own commits on main use) rather than writing git config. Related: [[commits-git-user-only]].
