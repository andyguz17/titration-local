---
name: no-loader-timers
description: never suggest a delay or threshold so a loader does not flash on short waits; showing it for milliseconds is fine
metadata:
  type: feedback
---

A loader shows when its wait starts and leaves when it ends, even for milliseconds. No delay, minimum time or threshold.

**Why:** Andy, 2026-12-16 (review of PR 609): whether a load will be short cannot be known, so a timer is guessing with needless imperative code; most applications just show the loader.
**How to apply:** do not raise loader flashes as findings nor propose timers. Same review: the header of an artifact is never blank while it loads, its layout holds. See [[loading-states-need-motion]].
