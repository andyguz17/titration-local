# Evidence digest for the council on clinical logic languages (2026-12-22)

External findings gathered by web research on 2026-12-22. Tags: [P] primary source read, [S] secondary or vendor claim, [U] unverified. The owner's rule: nothing from HeliosSoftware (HFS, the `cds` repo, `docs/reference/`, our ADRs) is evidence for a direction; it is current state only.

## Current state of Titration (constraints, not evidence)

- Every query is PostgreSQL over SQL-on-FHIR views run by HFS `$sql-run` (ADR 0039, 0040). 28 playbook calculations in `services/titration/playbooks/`, all SQL, none Python, none CQL.
- View columns typed date/dateTime/instant arrive as `text`. 20 of 28 calculations validate that text with a long regex before `CAST(... AS timestamptz)`, 46 occurrences; months by `substr(col,1,7)`. Example: `services/titration/playbooks/repeat-testing-during-a-stay/analyses/repeat-testing-during-a-stay/calculations/repeat_by_time_since_previous.sql`.
- The Assistant (an LLM) writes SQL for analyses; `services/mcp/Hfs/HfsTools.cs` tells it how to cast dates.
- CDS Hooks: a separate service answers CDS Hooks 2.0.1 with JWT/JWKS per EMR; a hook's logic is Python with a 400 ms deadline (ADR 0028). First designed hook fires on `encounter-discharge`.
- An earlier internal plan (`docs/reference/10-execution-engine.md`) says "CQL later as a CQL-to-SQL compiler, no engine". Treat as one hypothesis.
- `services/titration` is .NET 10; `services/assistant` is NestJS.

## CDS Hooks

- The spec standardises discovery, request/response, client JWT; never mentions CQL; "not prescriptive about how this request is actually processed" [P] cds-hooks.hl7.org/2.0
- Current 2.0.1 on FHIR R4; 3.0.0 ballot exists. Maturity: patient-view and order-sign 5, order-select 4, encounter-discharge/encounter-start 1 [P].
- Prefetch and FHIR token optional for the EHR; a service must cope with none [P].
- Latency: spec SHOULD "on the order of 500 ms"; Da Vinci CRD SHALL 5 s for 90% [P].
- Epic: patient-view, order-select, order-sign; no discovery, configured per hospital; in production at all Epic sites 2022 [P JAMIA + search excerpts]. Oracle Health partial [S]. athena order-select [P toc only]. Others and non-US [U].
- CQL appears only in FHIR's optional "CDS on FHIR" mapping (PlanDefinition + CQL Library) [P].
- HTI-4 certification criteria make EHRs CDS Hooks 2.0.1 clients (voluntary); no rule mandates CQL for decision support [P/U].
- Production services: CDC opioid guideline uses CQL (calls scaling it "bleeding-edge") [P]; MDCalc in Epic production uses plain rules, no CQL [P]. No lab-stewardship CDS Hooks deployment found.

## CQL versus SQL on dates

- CQL has variable-precision dates with uncertainty (null when undecidable), intervals with open/closed bounds, a full interval algebra, duration vs difference, UCUM quantities, terminology (value sets) and a patient context built in [P cql.hl7.org].
- PostgreSQL has tstzrange/daterange, &&, @>, <@, -|-, range_agg; no partial-date type, no uncertainty, timestamptz loses the original offset, NULL bound means infinite [from documentation, not executed].
- SQL-on-FHIR maps date/dateTime/time to character columns by default, only instant to timestamp [P]. Working group July 2025: "FHIR dateTime is a range, not a point"; lowBoundary()/highBoundary() give two typed instants [P]. One engine lacked those functions in 2024 [S].
- Even CQL tooling has disagreed on day boundaries (CYPRESS-2297; EKI-16) [S].

## Engines (cql-tests-results, suite of 1,731; Interval 412 + DateTime 317 = 42%)

- cqframework reference (Kotlin, JVM + npm `@cqframework/cql` 5.9.0, Apache-2.0): 1569 pass / 159 fail; release 5.9.0 carries ~25 date/interval/precision fixes; 289 open issues [P].
- cql-execution (JS): 1692 / 64 fail / 86 skip [P].
- Firely CQL SDK (.NET 10, BSD-3, NCQA-backed, compiles ELM to C#): 1669 / 112 fail; README warns of deviations from other engines [P].
- Google Go engine: "experimental", v0.0.2 June 2024 [P]. Blaze (Clojure): subset, fast on its own store [P]. Rust: octofhir-cql (one contributor, self-reported 100%), rh-cql early [P/U].
- Per patient: 2,745 bundles/s measured on Java for a small library [P issue]; "about 1 ms per member" industry norm per an Optum engineer [P call notes].
- NCQA: SQL "is highly optimized for relational data operations"; CQL performance "depends on underlying implementation" [P].
- No peer-reviewed benchmark of a CQL engine against SQL on the same measure found.

## CQL to SQL

- Optum: CQL → relational algebra → ViewDefinition → SQL, "early numbers" ~1M members/s on DuckDB, no repo [P call notes, self-reported].
- Health Samurai: 12 CMS measures translated to SQL with an AI assistant, matched on 530 patients [P vendor].
- Databricks accelerator 0.3.0 unsupported; Microsoft SDK 3 measures [P].
- Working group: "going straight from ELM to SQL fails"; AI "struggles with CQL's date and interval rules"; CQL framed as a specification language, "You are not forced to run it" [P call notes].
- Firely: only basic CQL transpiles to SQL; "easier to execute CQL natively" [P].
- No production deployment found.

## Where CQL is required

- CMS eCQM/dQM (proposed FHIR transition 2028, FHIR-only 2030), NCQA digital HEDIS (2030, certified engine), Da Vinci DTR clients, WHO SMART Guidelines L3, CPG-on-FHIR [P/S].
- Not required: CDS Hooks, CRD, internal analytics.

## The Bryn Rhodes conversation (Out of the FHIR, 2026-12-15) — interested party (CQL author, Smile Digital Health)

- SQL lacks intervals, terminology, a shared model; doable but "scaffolding" to get right "every time you need it, which is everywhere".
- CQL is a conceptual language; run natively, as SQL or JavaScript, "doesn't matter".
- "We abandoned the SQL approach": fast at population level, not per patient, and one database fell over on size; they run per-patient CQL over FHIR in Parquet/Spark in chunks of ~1,000.
- "I don't think you want every AI agent reinventing what clinical logic should look like"; CQL gives the AI a standard target; says AI writes good CQL.
- Same logic for single-patient decision support and a 3-million-patient query.
- Claims vendor engines now share a test suite and agree on CMS and HEDIS measures (earlier differed, e.g. lists of nulls). No published results.
- CDS Hooks not mentioned.
