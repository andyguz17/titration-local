---
name: ovigen-ports-off-limits
description: "OviGen (another app of Andy's) used to hold 5174/3000; since 2026-10-27 it no longer runs, so Titration uses its default ports again; never touch OviGen if it reappears"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1c5a1590-c6b6-4bc8-b256-d1b49cf5e6f8
  modified: 2026-10-27T16:17:20.214Z
---

Andy said on 2026-10-27: "Ya no tenemos ovigen corriendo, entonces quita tus temporales". The temporary port overrides in apphost/apphost.cs (web 5184, assistant 3010, mvp 5173) were reverted, so Titration runs on its configured defaults (web 5174, assistant 3000).

History: OviGen listened on 5174 (web) and 3000 (node), and its Docker containers (names start with `ovigen-`) held 5433, 5447 and 3100. Andy said (2026-10-20): "No puedes tocar nada de ovigen, abre otros puertos temporales si es necesario".

**Why:** the collision is gone, and temporary overrides left in the working tree are noise Andy has to clean up.

**How to apply:** use the default ports, but check `docker ps` and the listening ports before a run. If an OviGen process or `ovigen-` container shows up again, never stop it; fall back to temporary ports (5184/3010) without committing them. Throwaway validation PostgreSQL containers still pick a port checked free with `docker ps`. Related: [[local-delivery-workflow]].
