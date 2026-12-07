# Epic 03 · A richer shape of each resource type

Feature: `hfs-native-sql-run` · Status: see `state.json`

## Goal

When the Assistant asks what a resource type looks like, the answer also says what kind each element is (code, text, number, boolean, date, reference), which resource types its references point to, which values the elements FHIR declares as codes hold, the first and last day of date elements, the range of numeric ones, and what is inside extensions, by their url. The sample behind it is spread across the sources that loaded the type. It is still about structure: no name, identifier or free text is in it.

## Why this is one testable unit

A person asks titration `GET /analyses/data/shape/Observation` with `curl` and reads the new fields; posts two small test resources with an extension into HFS and sees the extension's url in the shape and not its free text.

## Start

```sh
Hfs__Image=hfs Hfs__ImageTag=local python3 /home/andres/Helios/titration/.claude/workflow/stack.py hfs-native-sql-run up
```

Open: http://localhost:5374. Ready when: the Shell shows. Load the sample as `/home/andres/Helios/titration/.claude/workflow/features/hfs-native-sql-run/validation-common.md` says.

## Scenarios

### S1 · Kinds, values and ranges

- Given: the sample is loaded
- When: `curl -s -H 'X-Organization-Id: northgate-health' http://localhost:5362/analyses/data/shape/Observation`
- Then: `status` is of kind `code` and lists its values with counts (`final` among them); `subject` is of kind `reference` and names `Patient`; the element that holds the date-time of the observation is of kind `date` with `from` and `to`; a numeric element has `min` and `max`

### S2 · Free text stays out

- Given: the sample is loaded
- When: the shape of `Patient` is read
- Then: `gender` lists its values; `name.family` is of kind `text` and has no values; no family name of a patient is anywhere in the answer

### S3 · Extensions by url

- Given: two test resources of type `Basic` with an extension `http://example.org/val/flag` holding a code and one `http://example.org/val/note` holding a free text
- When: the shape of `Basic` is read
- Then: both urls appear in element paths, the code's values are listed, and the free text is not in the answer

### S4 · The Assistant's tool carries it

- Given: the mcp service is up
- When: the tool `titration_get_resource_shape` is called for `Observation`
- Then: its result has the same kinds, values and ranges

## Tickets

| Ticket | Size | Depends on | Summary |
|---|---|---|---|
| `01-fhir-element-definitions` | M | none | Titration knows the type FHIR R4 declares for an element |
| `02-shape-kinds-values-ranges` | M | `01` | The shape answers kinds, reference targets, code values, ranges and extensions |
| `03-shape-sample-across-sources` | M | `02` | The sample is spread across the sources that loaded the type |
