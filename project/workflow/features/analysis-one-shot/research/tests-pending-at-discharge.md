# Research note · Tests pending at discharge

Source material for the `analysis-types` skill of ticket `04-one-shot-describe/01-tpad-analysis-type-skill`. Public literature only, gathered 2026-10-27 from search snippets (not full papers); figures are indicative ranges, not citations to repeat verbatim. The skill distils this into general knowledge that informs a Plan; it never prescribes blocks or steps.

## What the analysis is about

A test is pending at discharge (TPAD) when it was ordered or collected during the stay and had no final result when the patient left. The clinical worry is a result that comes back after discharge, is abnormal, and nobody acts on it. The utilization worry is the cost and volume of tests ordered late in the stay, especially on the day of discharge, that were not needed for inpatient care. The repo's own definition and measures are in `docs/reference/15-first-analysis-tests-pending-at-discharge.md`.

## What the literature says (ranges)

- Prevalence: between roughly 40% and 100% of discharged patients have at least one test pending, depending on population and on how "pending" is defined. Sub-acute discharges around a third. Pediatrics and adults are not comparable.
- Actionability: about 30% to 40% of pending tests return a potentially actionable result; of results returning after discharge, around 40% are abnormal and two thirds of those potentially actionable.
- Follow-up gaps: 20% to 60% of such results get no documented follow-up. Discharge summaries mention only about 16% to 18% of pending tests, and name the follow-up provider in about two thirds of cases.
- Send-outs: reference-laboratory tests have long turnaround, so anything sent out late in the stay returns after discharge. Showing send-out cost and turnaround at order entry reduced send-out orders by about a quarter in one program.
- Order sets: many late tests come from standing or recurring orders whose duration nobody cancelled before discharge. Testing within about 12 hours of discharge is suspected to be mostly standing orders.
- Waste: estimates put unnecessary inpatient laboratory testing at 30% to 50% of tests; "daily labs" are the usual target. Some peri-discharge testing is appropriate and hard to tell apart from the unnecessary kind, so the analysis separates by test, not by blanket rule.
- Ownership: surveys put responsibility on the outpatient primary care physician first, then the discharging team; later frameworks make it shared (hospital, ordering and discharging physicians, laboratory, patient). Automated notification shortened time to documented action from about 14 to 9 days.

## What usually matters in a TPAD analysis

Grain and denominators first: a *rate* is discharges with at least one pending test divided by discharges in the period; counts are per test or per discharge. Confusing orders with discharges is the common mistake.

- Pending rate over time (weekly), by service line, by ordering or entering provider.
- Which tests: the top tests by pending volume, with their category, turnaround class and send-out flag. Routine tests that are pending because of standing orders look different from expensive or long-turnaround tests that could have been ordered earlier or avoided.
- When they were ordered: tests placed or collected on the day of discharge, and the share of all pending tests they represent.
- What happened next: hours from discharge to result, the never-resulted tail (no final result within 30 days), and the abnormal (actionable) share among those that resulted.
- Cost angle: pending volume weighted by test cost or by category, send-out share, and the cost of day-of-discharge tests. The sample data carries no prices; the analysis can still rank by volume and flag send-outs and long turnaround.
- Follow-up: whether a follow-up owner is documented, when the data has it (often it does not).

## Data that usually intervenes (this product's views)

`v_pending_at_discharge` (one row per pending order with discharge time, service line, patient type, providers, LOINC and display, category, turnaround class, send-out flag, resulted time, hours to result, never-resulted flag, abnormal flag), `encounters` (the denominator: discharges in the period), `lab_orders`, `lab_results`, `lab_reports`, `test_catalog` (category, turnaround class, send-out), `providers`. Parameters bound by name: `:period_start`, `:period_end`, `:service_line` ("all" means every service line).

## Pitfalls seen when drafting this analysis

- The row-level pending list is thousands of rows (the sample yields 2,500 to 5,000). A block that lists it is slow to read and useless as a chart source; aggregate in SQL and keep any row-level block small and out of the Document.
- "Pending" needs the precise definition: final, amended or corrected results count as resulted; cancelled and entered-in-error orders are excluded; add-on orders placed after discharge are a separate count, not pending.
- Rates need the discharge denominator from `encounters`, not the pending view.
- SQLite dialect: weekly buckets with `strftime`, no `date_trunc`, no `EXTRACT`; one SELECT per block.
- A chart must name an output that an earlier block produced and columns that exist in it.
- The default period may hold few discharges for a narrow service line; an empty result is a signal to widen the filter, not a failure to retry blindly.

## Sources consulted

- Interventions to improve follow-up of laboratory test results pending at discharge, systematic review (PMC9491200)
- A systematic review of interventions to follow-up test results pending at discharge (J Gen Intern Med, 2017)
- Patient safety concerns arising from test results that return after hospital discharge (Ann Intern Med, 2005)
- Pending studies at hospital discharge: a pre-post analysis of an EMR tool (J Gen Intern Med, 2014)
- Pending laboratory tests and the hospital discharge summary in patients discharged to sub-acute care (PMC3055980)
- Adequacy of hospital discharge summaries in documenting tests with pending results (PMC2726888)
- Why the tests left behind at discharge matter (Clinical Laboratory News, 2025)
- Will anyone see this test result? (Lab Medicine blog, 2017)
- Interventions to reduce inpatient lab costs (Clinical Laboratory News, 2016)
- Should "daily labs" be a quality priority in hospital medicine? (Cleveland Clinic Journal of Medicine, 2022)
- Follow up on tests pending at discharge (Patient Safety Solutions, 2020)
