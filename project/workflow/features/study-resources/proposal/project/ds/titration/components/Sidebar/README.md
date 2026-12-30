The app navigation: 295px expanded, collapsible to a 76px rail.

**Use when** on every page. Order: brand ("Titration" with the organization name under it), a divider, then Work (Home, Analyses, Reports), Operate (CDS Hooks, Data) and Manage (Admin) under 10px uppercase headers.

**You provide** `a.nav-item` links with a 16px line icon and `nav-item__label`; mark the current page with `aria-current="page"` (or `nav-item--on`). The only count is Home's attention total (`count`). With one organization put `span.brand__org` under the name; with several use `button.brand__org-btn` with a down icon, which opens the organization menu. Toggle `sidebar--rail` for the rail: labels and counts hide, headers become dividers.

**Do** show only the sections the user's role can open.
**Don't** add a tenant selector box, nest items, or add counts beyond Home.

**Decided in** Shell refinement, 2026-10-08: the organization is a quiet line under the brand, not a box; a menu exists only when the user belongs to several.
**Tokens:** `--bg`, `--divider` (the edge and the rule under the brand, one hairline), `--surface` (current item), `--sidebar-width`, `--rail-width`, `--muted`, `--text-strong`.
