# Assignment 8 | Review and source record

Review date: 2026-10-27.

## Scope and status

The user requests the Assignment 8 deliverables and their source files in the resources repository.
The user also authorizes the creation of proposed dates, estimates, and risks.
The plan does not record team approval or owner interviews.
The team checks the proposed values before it adopts the plan.

The assignment text supplies the required content and file locations.
Its example names and MQTT tasks do not describe Pulse.
The plan uses the actual Pulse members and C1-C6 modules.
The original assignment text remains unchanged in the assignment folder.

The assignment states that the team owns the estimates, ownership decisions, and risk analysis.
The generated values remain proposals for team review.
No file claims that the team supplies these estimates.

## Repository review

| Repository | Evidence and result | Effect on the plan |
| --- | --- | --- |
| resources | Project-Description.md, User_Stories.md, D0-D2, contract, constraints, meeting record, and Git history | Use the exact team names, module names, owners, scope, and acceptance checks. |
| monorepo | Node buffer, Node identity and transport code, Edge scheduler, Hub store, protocol definitions, Builder validation, and test sources | Plan the work that separates current code from D2. Do not claim that existing test files prove a passing run. |
| architecture-development | Architecture narrative, redevelopment specification, and pitch | Use these as earlier context. D2 controls the required release. |
| landing-page | README, package manifest, and source file inventory | Treat the site as project presentation work. Do not add a dashboard to the delivery release. |
| pitch-page-jacob | README, package manifest, and source file inventory | Treat the site as pitch material. Do not add site tasks without a D2 requirement. |

## Baseline revisions

- `resources`: `2fca892e8262ba0b1a4f50e24eebb0a0031f7fa6`.
- `monorepo`: `c845c4e440d5767e20f0f9cb5da4c1e112c9a8ef`.
- `architecture-development`: `585d04a483744b52dea88d07dd901aac2063e303`.
- `landing-page`: `0d4a20553501429c8986e397f3d2c5d1edcf7c40`.
- `pitch-page-jacob`: `4961f1420cfbe6edfedcfd7c4557f05cf46a9e92`.

## Findings that control the task list

| Finding | Source | Planned response |
| --- | --- | --- |
| The Node keeps deliveries in memory and keys awaiting work by message ID. It has a retransmit count. | monorepo/packages/node/src/buffer.rs | T4 adds durable composite keys and deadline-based retries. T13 checks board recovery. |
| The current transport uses Reticulum. The README still describes an older UDP path. | monorepo/packages/node/src/node.rs; Cargo.toml; scripts/interop_rnsd.sh | T7 checks the real TCP baseline. The plan does not add a separate UDP adapter. |
| The public identity has 128 hex characters. The sender hash has 16 bytes. | monorepo/packages/node/src/identity.rs; node.rs | Keep the D1-D2 identity contract. Do not plan a new identity format. |
| The shared local protocol remains version 1. The health model lacks the D2 sensor and storage reports. | monorepo/packages/common/protocol/proto/pulse/v1/rpc.proto | T1 defines the coordinated v2 change. T6, T9, and T15 add reports. |
| The Edge returns after a failed publish. Its scheduler does not hold the same pending sample through a new session. | monorepo/packages/edge/src/scheduler.rs | T6 and T15 preserve the pending request and show paused or stopped sensors. |
| The Hub uses a flat readings table and INSERT OR IGNORE. | monorepo/packages/hub/src/main/java/dev/pulse/hub/ReadingStore.java | T3 adds the D1 relational model and content comparison. T9 adds rejection and disk checks. |
| The Builder has configuration checks and output splitting. D2 adds workload, profile, and atomic-directory rules. | monorepo/packages/builder/src/config.rs; resources D2 section 2.6 | T5, T8, and T14 complete these rules. |
| The earlier meeting record shows $1,000. The contract, constraints, and D2 use $200. | resources/docs/meetings/2026-09-11-first-advisor-meeting.md; contract; constraints; D2 | Use $200. Check a second radio endpoint and RTC at M1. |
| D0 has older carrier, identity, and retry descriptions. D1 and D2 state the changes. | Supplied D0 and D1 PDFs; consolidated Assignment 7 PDF | Retain D0 names. Use D1-D2 behavior for implementation tasks. |
| D2 excludes a dashboard, OTA, multiple Hubs, and automatic backup. | resources/documents/sd1/Design_Diagrams/D2_Detailed_Design.md | Keep these features outside the required release. |

## Calendar basis

The supplied Assignment 8 file gives the deadline as October 28, 2026, at 11:59 p.m.
The source set has no Week 1 course calendar or syllabus.
The plan derives the Week 14 target from the August 24 term start.
It marks November 25 as a provisional report date.
It does not invent missing course assignment names or claim an official final demonstration date.
M1 requires the team to add every missing graded deliverable from the course calendar.

The [UC calendar for 2026-2027](https://www.uc.edu/about/registrar/calendars/academic-year-calendars/2026-2027.html) supplies the term and break dates.
The review checks this source on October 27, 2026.
Fall exams run from December 6 through December 12.
Spring classes start on January 11 and end on April 23.
Spring break runs from March 15 through March 21.
Spring exams run from April 24 through April 29.
The plan protects the winter interval from December 13 through January 10.

No record supplies member co-op dates or weekly availability.
M1 requires an availability check.
The plan reserves the listed task hours and separate review hours.

## Attached source record

The review extracts each PDF once with LiteParse.
The files below remain in their original locations.
The hash identifies the reviewed version.

| File | SHA-256 |
| --- | --- |
| Assignment_7_Consolidated.pdf | `399d030b9ff661250fc672f44cbd61d3cf06d20a40ef6673a7de7b67813cf649` |
| assignment-8.md | `883a55ebeb34d28c5256d6185525d4ce92b39cca4b0855e00e6aa48c7627bf33` |
| D0_High_Level_Design.pdf | `b95787e18d60cac0d63e180798a193740a4dc5f7d08cdaaa33ba510bdb438d13` |
| D1_Detailed_Design.pdf | `9ce08d9ed5b3f2d941a7e85f9b6bcb3d28baf9992234b0ac24a3f27a78e70c0b` |
| User_Stories.pdf | `a713c7dee8ce5ad4ddf446b31fb0ceaad3da6ca56bbfecb706e52dc6e191bb25` |

## Task completion checks

The task owner records the command, source revision, result, and evidence path.
The reviewer checks the result before the next gate.
A test source alone does not prove that the task passes.

### T1 | Develop the C3 Node protocol v2 and signed delivery policy.

Primary owner: Jacob Cohen.

Rust and Java vectors agree on v2. Old peers fail compatibility checks. Signed policy fields use new Protobuf tags.

### T2 | Specify the C1 Sensor Driver bounds and the hardware inventory.

Primary owner: Sujal Choukse.

Record the sensor, bus, RTC, second radio endpoint, owned boards, and purchase costs. Define the five-second deadline and maximum payload.

### T3 | Develop the C5 Hub relational schema and duplicate checks.

Primary owner: Yatharth Bajaj.

Check Origin, Sensor, Envelope, and Reading constraints. Reject conflicting duplicates. Preserve identical retries and atomic commits.

### T4 | Develop the C3 Node durable Linux spool and expiry rules.

Primary owner: Jacob Cohen.

Persist before acceptance. Recover original deadlines. Check composite keys, full queues, corrupt records, failed cleanup, and retries until expiry.

### T5 | Develop the C6 Builder workload and configuration checks.

Primary owner: Sujal Choukse.

Check 183 minimum records for three 60-second sensors, reference capacity 256, loopback access, one Hub, driver registry, and power role.

### T6 | Develop the C2 Edge held samples and sensor health reports.

Primary owner: Yatharth Bajaj.

Keep identical IDs and bytes after uncertain admission. Test queue-full pause, reconnect, stopped sensors, and stale health after 15 seconds.

### T7 | Validate the C4 Transport Adapter TCP path and peer checks.

Primary owner: Jacob Cohen.

Run the pinned Reticulum TCP path through the Python reference daemon. Check wrong-peer receipts, forged origins, and a restarted transit node.

### T8 | Develop the C6 Builder atomic output and deployment checks.

Primary owner: Sujal Choukse.

Publish one complete output directory. Check concurrent writers, disk failure, unchanged inputs, and matching driver registries.

### T9 | Develop the C5 Hub rejection and storage health reports.

Primary owner: Yatharth Bajaj.

Send signed FAILED only for permanent trusted errors. Send STORED after commit. Check disk warnings, transient failures, and retention.

### T10 | Develop the C3 Node ESP32 queue interface and firmware build.

Primary owner: Jacob Cohen.

Build the bounded local queue interface for ESP32-S3. Record stack, heap, firmware size, and reproducible board commands.

### T11 | Develop the C1 Sensor Driver hardware sampling and fault tests.

Primary owner: Sujal Choukse.

Read the selected sensor. Check timeout, invalid values, disconnected bus, fixed payload bounds, and unchanged envelope fields.

### T12 | Develop the C5 Hub sensor decoder and trusted device setup.

Primary owner: Yatharth Bajaj.

Decode the selected sensor and provision Origin and Sensor rows. Reject unknown sensors and unapproved device identities.

### T13 | Develop the C3 Node LittleFS recovery and RTC checks.

Primary owner: Jacob Cohen.

Check the 2 MiB partition, 256 records, power-loss recovery, clock rollback, oscillator-stop flag, missing RTC, and safe cleanup.

### T14 | Develop the C6 Builder board and radio profile checks.

Primary owner: Sujal Choukse.

Bind the encoder revision and overhead to a profile. Reject oversized samples and receipts. Check capacity, UTC setup, and battery forwarding.

### T15 | Develop the C2 Edge embedded scheduling and health checks.

Primary owner: Yatharth Bajaj.

Run sensor timers through bounded local queues. Check held samples, skipped ticks, health heartbeats, and reconnect without new IDs.

### T16 | Develop the C4 Transport Adapter LoRa scheduler and airtime gate.

Primary owner: Jacob Cohen.

Serialize data and receipts. Apply earliest-deadline selection, round-robin ties, a one-second minimum gap, and the profile gate.

### T17 | Test the C4 Transport Adapter packet bounds and radio capacity.

Primary owner: Sujal Choukse.

Measure complete payloads at 255 bytes and one byte above. Reserve receipt traffic. Record usable send rate and approved bench settings.

### T18 | Test the C2 Edge and C5 Hub delivery faults on the board.

Primary owner: Yatharth Bajaj.

Use the established TCP carrier for board tests. Check stored receipts, duplicates, signed rejection, disk failure, and lost responses before LoRa integration.

### T19 | Validate the C3 Node backlog recovery and board resource limits.

Primary owner: Jacob Cohen.

Run integrated LoRa outage and restart tests. Check deadline-aware drain, no bursts, RAM, flash, power, and expiry under overload.

### T20 | Validate the C1 Sensor Driver and C6 Builder acceptance evidence.

Primary owner: Sujal Choukse.

Run US-01 to US-05 and all published acceptance checks. Record commands, logs, database counts, queue state, and the operator guide.

### T21 | Document the C2 Edge and C5 Hub release and final demonstration.

Primary owner: Yatharth Bajaj.

Freeze the integrated release. Rehearse the complete path. Package the report, source revision, known limits, and handoff record.

## Acceptance coverage

| Requirement | Main task evidence |
| --- | --- |
| US-01 and AC-01.1: one stored envelope and no pending delivery | T4, T16-T20; restore the link with time for transmission, commit, and receipt. |
| US-02 and AC-01.2: preserve work and repeat the receipt for identical retries | T3, T4, T9, T13, T18-T20; compare the queue and database after restart and lost receipt. |
| US-03 and AC-02.1: accept a valid Linux configuration | T5, T8, T14, T20; check exit status 0 and the correct identity format. |
| AC-02.2: list sim-env once | T5, T8, T20; compare the Builder and Edge registries. |
| AC-02.3: reject a missing driver and preserve the source | T5, T8, T20; compare the source hash and the reported driver list. |
| US-04: add a driver and decoder through stable contracts | T2, T11, T12, T20; compare the envelope definition before and after the extension. |
| US-05 and AC-01.3: reject an unapproved sender with zero stored rows | T1, T7, T12, T18, T20; check the receiver log and database. |

## Check record

The build checks the task count, names, owner shares, dates, dependencies, reserves, phase coverage, and totals.
The PDF review checks all rendered pages for readable text, table bounds, and page breaks.
The plan uses static code review to identify work.
This task does not run the product tests or claim that D2 features already work.

## Team adoption steps

1. Check the course calendar and syllabus.
2. Check every proposed estimate and task owner.
3. Record member availability and co-op dates.
4. Confirm the hardware inventory and $200 cost ledger.
5. Update plan.json with the team decisions.
6. Run build_plan.py.
7. Check the PDF and submit the same complete file for each member.
