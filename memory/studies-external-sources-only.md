---
name: studies-external-sources-only
description: "In a state-of-the-art study, HeliosSoftware's own repos and docs are never cited as sources or evidence"
metadata:
  node_type: memory
  type: feedback
  originSessionId: db4e3da7-b913-4bba-84f6-918f696526cf
  modified: 2026-12-22T17:43:24.640Z
---

In a study or state-of-the-art research, nothing from HeliosSoftware (Titration's reference architecture, HFS, the `cds` repo, our ADRs) is cited as a source or used as evidence for a direction. It may appear only as "where we are today" and as constraints.

**Why:** Andy, 2026-12-22, during the CQL / CDS Hooks study: those things are our own research in progress, nothing standard; we cannot cite ourselves when we are the ones investigating. I had reported the reference architecture's "CQL-to-SQL, no engine" line as if it were a finding.

**How to apply:** ground conclusions on external primary sources (specs, vendor docs, engine repos, regulation, implementer reports). Treat an earlier internal position as a hypothesis to test against them, on equal footing with the alternatives.
