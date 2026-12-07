---
name: paint-disabled-until-live
description: "A drawn control whose functionality does not exist yet is painted disabled, never wired to a stand-in; it is enabled by the feature that makes it real"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7d998028-f74c-4443-86ce-20ed011d2ca1
  modified: 2026-11-23T13:26:05.397Z
---

Andy, 2026-11-20, during /analyze shell-frame: "Nunca mentimos, si esa funcionalidad aún no existe, simplemente se muestran como deshabilitados; el momento que la funcionalidad esté viva se habilitan nuevamente. Hoy pintamos, pero no intentamos ponerle funcionalidad a algo que aún no funciona."

He rejected my recommendation of wiring New conversation and the Recent rows of the new menu to the old Assistant dock until the Conversation page exists.

Repeated 2026-11-23 during /analyze conversations-page, for data: I offered to fill the "What it saved" column from the Assistant's step links until the Library exists. He declined: "si no existe aún, simplemente se pone vacío o un badge de coming later, no necesitamos inventar o crear información de forma temporal". So the rule covers columns and filters too: leave them empty or marked as coming later, never derive stand-in data.

**Why:** the product never lies; a temporary behaviour presents something as working that is not the real thing, and it is throwaway work.

**How to apply:** when a feature draws an entry, button or row whose target belongs to a later feature, plan it as visible and disabled, with no placeholder page, no redirect to an old screen and no interim wiring. The later feature enables it. Scenarios that need the missing target move to that later feature. Do not offer "interim wiring" options in briefings (my interpretation: this holds for every module of the conversation-first rebuild, see [[product-flip-chat-first]]).
