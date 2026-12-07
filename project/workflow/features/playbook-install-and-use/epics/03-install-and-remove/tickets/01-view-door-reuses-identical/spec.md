# Ticket 01 · The view door reuses an identical view for a playbook

Feature: `playbook-install-and-use` · Epic: `03-install-and-remove` · Size: S · Depends on: none

## Read first

- `docs/modules/12-playbooks/playbook-install-and-use/brief.md`
- `/home/andres/Helios/titration/.claude/workflow/features/playbook-install-and-use/brief.md` (decision 8; "Contracts fixed here")
- `AGENTS.md` (rules 1, 2, 9, 11, 12, 13, 20)
- `.agents/skills/backend/SKILL.md`
- `docs/decisions/0037-views-made-by-the-assistant.md` (points 4 and 6, and the "Later" line about playbooks)
- `services/titration/Titration.Application/Analyses/CreateView/` (the door: `CreateViewCommand.cs`, `CreateViewHandler.cs`, `ViewDefinitionDraft.cs` where the tag `made-by-assistant` is set, `ViewRejections.cs`, `ViewCreationTurns.cs`)
- `services/titration/Titration.Application/Analyses/Data/IViewWriter.cs`, `services/titration/Titration.Infrastructure/Hfs/HfsViewWriter.cs`, `HfsCalls.cs`, `HfsViewCatalog.cs`
- `services/titration/Titration.Tests/Analyses/CreateViewTests.cs`, `Titration.Tests/Hfs/HfsViewWriterTests.cs`, `Titration.Tests/Hfs/HfsViewsIntegrationTests.cs` (the `LoadedHfs` fixture)
- `services/titration/README.md` (the `POST /analyses/views` paragraph and the HFS section)

## Requirement

The view door of ADR 0037 (`CreateView`) gains a second way in, used only by a playbook install (ticket 02): "make this view for the playbook `<id>`, or tell me it is already there". It answers the view and whether it was **created** or **reused**.

- No view has the name: the view is made under every rule the door already has (a valid definition, a resource type that has data, one row readable through it, removed again when it is not), and is tagged as coming from a playbook instead of as made by the Assistant. Outcome: created.
- A view has the name and its definition is identical: nothing is written, the held view is answered. Outcome: reused.
- A view has the name with a different definition, or the name is a column of a view: refused as `name-taken`, nothing is written or changed.

The Assistant's way in (`POST /analyses/views`, the MCP tool behind it) does not change in any respect.

## Acceptance

1. Given no view named N, when the playbook way is asked for a valid definition named N, then the view is saved once, the outcome is created, and the stored ViewDefinition has `id` N, `url` `http://titration.helios/views/N`, `status` `active` and a `meta.tag` with system `http://titration.helios/tags` and code `from-playbook`, and no tag with code `made-by-assistant`.
2. Given a view made in statement 1, when the playbook way is asked again with the same definition, then nothing is saved, nothing is removed, the outcome is reused and the view answered is the held one.
3. Given a view named N whose definition differs in any property other than `meta` (a column path, a description, the `where`, the resource), when the playbook way is asked for N, then it is refused as `name-taken` and the held view is unchanged.
4. Given a view that has a column named N, when the playbook way is asked for a view named N, then it is refused as `name-taken`.
5. Given a view named N made by the Assistant's way with a definition identical to the one asked, when the playbook way asks for N, then the outcome is reused and the held view keeps its own tag (it is not tagged again).
6. A new view asked through the playbook way is refused exactly as the Assistant's way refuses it: `invalid-definition`, `no-data`, `not-answerable` (the view is removed again), and `hfs_unavailable` when HFS cannot be reached; a reused view goes through none of those checks.
7. A view created through the playbook way is usable at once, as one the Assistant makes: the kept list of views of the Organization is forgotten and the view is in the kept data profile. A reused view changes neither.
8. Through `POST /analyses/views`, a definition whose name is held with an identical definition still answers 422 `name-taken`; the view it creates still carries the tag `made-by-assistant` and never `from-playbook`. Every existing test of `CreateViewTests` passes unchanged.
9. A playbook-way call and an Assistant-way call for the same Organization take turns with each other: sent at once for the same free name with different definitions, exactly one view is saved and the other call is refused as `name-taken`.
10. Against a real HFS: a view created through the playbook way and asked again with the same definition is reused (what HFS adds on storage does not make it "different").
11. One `analysis.create_view` log line per playbook-way call carries the Organization, the playbook id, the view name, the resource type, the outcome (`created`, `reused` or the rejection code) and the duration; never the definition.

## Constraints

- Decision (analyst): the tag of a playbook's view is system `http://titration.helios/tags`, code `from-playbook`. It replaces `made-by-assistant` on that view; a view carries one of the two, never both.
- Decision (analyst): "identical" means the held ViewDefinition, with `meta` left out, equals what the door would store for the definition asked (the definition as given plus `id`, `url`, `status`), compared as JSON values: the order of properties does not matter, the order of array items does. Only a view found under the same name is compared; the tag of the held view plays no part.
- Decision (analyst): the playbook way is called from inside the service only. No HTTP route and no MCP tool reaches it, the OpenAPI document does not change, and it takes no `Idempotency-Key` (asking twice is safe by reuse).
- Decision (analyst): in the log line, the place where the Assistant's line names the user names the playbook id for a playbook-way call. The existing line of the Assistant's way keeps its text and fields.
- The door stays the only place a view is written (ADR 0037 point 6): the new way lives in `Application/Analyses/CreateView`, and `HfsViewWriter` stays the only writer to HFS. A held view is never replaced, on either way.
- Every call is Organization-scoped: a view of another Organization is neither seen nor reused; one test shows that an identical view held by another Organization does not count as held.
- Vocabulary of rule 9: Assistant, Conversation, Organization; never "chat", "tenant" (the HFS header name `X-Tenant-ID` is the one technical exception already in the adapter), "mapping", "import", "sync".
- Structured logs, no protected health information, never the definition or a `where` value.
- Follow the existing structure of the workspace; do not introduce a new pattern or dependency without stating it in the report.

## Out of scope

- The install itself, its endpoints, its table and removing the views of a failed install: ticket 02.
- Any change to `POST /analyses/views`, to `services/mcp` or to the Assistant's skill text.
- Showing in any list or page where a view came from.
- Replacing or updating a held view; a newer definition under the same name is `playbook-update`.

## Definition of done

- The new behaviour is tested in a class named `CreateViewForPlaybookTests` in `services/titration/Titration.Tests/Analyses/` (statements 1 to 9 and 11, and the other-Organization test), and statement 10 in a class named `PlaybookViewReuseIntegrationTests` in `services/titration/Titration.Tests/Hfs/` using the `LoadedHfs` fixture. The existing tests still pass, `CreateViewTests` without edits to its expectations.
- `pnpm --filter @titration/titration check` and `pnpm --filter @titration/titration test` are green.
- `services/titration/README.md` says, next to the `POST /analyses/views` paragraph, that a playbook install asks the same door for its views, that an identical held view is reused, and names the tag `http://titration.helios/tags|from-playbook`; the comment on `IViewWriter` and on the door that says who calls it is true again.
- No dead code, no commented-out code, no TODOs, no comment that repeats the code.
- Structured logs with ids, no protected health information, no secrets.
- Nothing committed; the report lists the files touched.
