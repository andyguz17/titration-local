# Epic 03 · Topbar and user menu

Feature: `shell-frame` · Status: see `state.json`

## Goal

The thin topbar sits above the centre: the "Ask or search" field with the platform key cap on the left, the theme toggle and the avatar on the right. The toggle switches the whole frame between light and dark and the choice is kept. The avatar opens a flat menu: the person's name and email, their access, Keyboard shortcuts, a disabled Sign out, and the version as the last line.

## Why this is one testable unit

A person sees the topbar, reads the key cap for their platform, clicks the toggle, reloads, and opens the menu. Every outcome is visible on screen.

## Start

```sh
pnpm --filter @helios/ui build
pnpm --filter @titration/web dev
```

Open: http://localhost:5174. Ready when: the topbar with the Ask field is visible above the page head.

## Scenarios

### S1 · The topbar and its key cap

- Given: the dev server on Windows or Linux
- When: the person opens the app
- Then: a 53 px topbar shows the field "Ask or search" with the key caps "Ctrl" and "K" on the left (on macOS "⌘" and "K"), and on the right a theme toggle and an avatar reading "MO"

### S2 · Theme toggle survives a reload

- Given: the theme is light
- When: the person clicks the theme toggle and reloads
- Then: the whole frame (sidebar, topbar, centre) is dark after the reload; clicking again returns to light

### S3 · User menu

- Given: the app is open
- When: the person clicks the avatar
- Then: a flat menu shows "Maya Okafor" and "maya.okafor@northgate.example"; a "Your access" section with "Roles: Analyst, Clinical reviewer", "Provider names: Hidden", "Assistant works on: De-identified sample"; "Keyboard shortcuts" with a "?" key cap; "Sign out" greyed out and not clickable; and "Titration v0.1.0 · Helios FHIR Server" as the last line. Nothing in it switches organization, theme or role. Escape closes it

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-topbar-and-theme-toggle` | M | `02-navigation/05-rail-persistence` | `Topbar` with `AskField` (platform key cap), `ThemeToggle` wired to the theme store, `TopbarAvatar`; the platform helper |
| `02-user-menu` | M | `01-topbar-and-theme-toggle` | Flat `DropdownMenu` from the avatar with the session values; Sign out disabled; version last |
