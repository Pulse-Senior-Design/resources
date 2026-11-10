# Pulse | Test and Validation Plan Draft

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj  
**Advisor:** Jeffrey Gundler  
**Course:** CS Senior Design I, Assignment 10  
**Version:** 0.1, November 4, 2026  
**Baseline:** Requirements Document v1.0 and Technical Specification v1.1, November 4, 2026 (design requirements unchanged from v1.0)

This is our plan for proving that Pulse moves accepted farm readings to one trusted Hub without silently losing or duplicating them. These are proposed checks, not results. Every case is **Not Run** until a teammate records the build, setup, command or action, raw evidence, and verdict. The component owners draft and run their cases; Yatharth coordinates the test record and a second member reviews failures. The three of us should confirm the targets and definition of done before treating this draft as our final agreement.

## 1. What is being tested this cycle

The release test scope is the seven **Must** requirements: REQ-01 (C2-C5 outage delivery), REQ-02 (C5 duplicate handling), REQ-03 (C3/C5 sender approval), NFR-02 (C3 identity and local access), NFR-04 (C3/C4 packet limits), NFR-05 (C1/C3/C5 timing), and NFR-08 (C3 durable admission). We also plan one direct check for each **Should** requirement: REQ-04 through REQ-07 (C1/C5/C6 configuration and extension), NFR-06 (C2/C3/C5 shared vectors), NFR-07 (C4 radio pacing), and NFR-09 (C6 usability). REQ-08 (C2/C3/C5 health) is a **Could** check. TC-001 through TC-017 retain the Week 9 matrix's base IDs; a decimal suffix identifies an individual case. TC-009 and TC-011 remain reserved because NFR-01 and NFR-03 were withdrawn.

This draft tests the Linux Reticulum/TCP path first. ESP32-S3, LittleFS, DS3231, and LoRa cases run when the board and second radio endpoint are available. We will not claim field readiness from a Linux-only pass. The first hardware build uses one real test sensor; `sim-env` and three seeded sensors supply repeatable load. Sensor accuracy means that decoded values equal known fixture values; physical calibration is outside this release until we select the real sensor and its tolerance.

Out of scope are the documented **Won't** items: multiple Hubs or failover, UDP, fragmentation or LoRa long packets, a dashboard or external alerts, automatic backup, runtime plugins, live configuration reload, over-the-air firmware, and unused decoder formats. We do not retest Reticulum's internal routing, SQLite's own engine, Java, Rust, the ESP32 silicon, or the SX1262 radio implementation. We test Pulse's boundary contracts and fault responses around them. An unadmitted sample held only in Edge memory is not covered by NFR-08; a 3,600-second expiry or signed permanent `FAILED` is a terminal failure, not a successful delivery.

## 2. Verification and validation strategy

We **verify** each requirement against its stated threshold with repeatable unit, integration, and system checks. C3/C5 data integrity and trust checks come first because one wrong `STORED` or one unauthorized row would mislead the farm. We then measure timing, capacity, Builder behavior, and the board path. Logs help diagnose a failure, but a receipt alone never proves storage: the database row and field spool are checked too. We preserve an unmodified fixture and reset the database, spool, keys, and clock between cases.

We **validate** the result with the people named in the user stories. A field technician and the advisor review the outage and recovery demonstration (US-01/02); a deployment engineer tries the Builder failure message (US-03); a sensor developer adds a driver and decoder (US-04); and the advisor or data steward reviews the sender-trust proof (US-05). Three classmates outside the team perform the NFR-09 timed walkthrough. Their comments and any changes to acceptance criteria are recorded separately from the automated pass/fail verdicts. The plan uses no machine-learning model.

| Layer | Approximate checks | Coverage focus |
| --- | ---: | --- |
| Unit and shared vectors | 18 | Validation, packet boundaries, time/queue transitions, codecs |
| Integration and fault injection | 19 | Edge-Node-Hub, SQLite transactions, identity, disk/clock faults |
| System and hardware | 9 | Ten-minute outage, load timing, power cycle, LoRa pacing |
| Stakeholder acceptance | 5 | Story walk-throughs, Builder usability, advisor review |

Counts are planning estimates; one numbered case may run at more than one layer. For hardware trials we record the selected sensor, known input or reference reading, decoded output, units, expected tolerance, three repeated readings, firmware revision, supply voltage, RTC state, radio profile, and observed packet/airtime. Until Q-01 and Q-04 are closed, we do not invent a sensor calibration tolerance or approved frequency/power setting.

## 3. Measurable success criteria

| Metric and requirement | Target | Measurement |
| --- | --- | --- |
| Outage recovery, REQ-01 | After a 600 s outage, `STORED` before 3,600 s from admission; one Hub envelope and reading; zero field copies | Timestamp admission and verified receipt; SQL counts and spool listing |
| Duplicate and trust accuracy, REQ-02/03, NFR-02 | One unchanged row after 3 identical arrivals; zero new rows for changed/unknown/bad-signature/wrong-origin packets | Compare stored bytes and SQL counts; inspect local rejection log |
| Durable retention, NFR-08 | 100% of unexpired admitted records recovered with same ID, bytes, deadline, up to 256 records | Compare spool manifest before/after restart or power cycle |
| Packet bounds, NFR-04 | TCP wrapper <=383 B; full encoded LoRa payload <=255 B; no fragments | Measure serialized wrapper and final radio frame at limit and limit+1 |
| Latency and sampling, NFR-05 | Admission p95 <1 s; Hub commit p95 <1 s; read <=5 s; retries >=30 s apart | Timestamp 30-minute runs; sort all observations and use nearest-rank p95; read/send logs |
| Config and extensibility, REQ-04/05/06/07 | Valid exit 0/zero errors; invalid exit nonzero; input hashes unchanged; each driver once; one sensor added with no protocol diff; complete output folder only | CLI output, hashes, directory diff, protocol diff, SQL row |
| Portability and radio, NFR-06/07 | Same vectors pass on Rust Linux/ESP32 and Java Linux; one transmission at a time, next starts >=1 s after previous ends | CI/build logs and radio start/end trace |
| Health, REQ-08 | Sensor stale after 15 s without heartbeat; disk stale after two missed one-minute reports | Stop reports; timestamp health status and reason |
| Usability, NFR-09 | At least 2 of 3 first-time testers fix `missing-driver` in <=5 min on first attempt | Independent stopwatch and corrected config validation |

The reference load is three sensors per field Node, one sample per sensor every 60 seconds, a 256-record queue, and one Hub. The desktop commit run uses 10 Nodes, 30 sensors, and 0.5 samples/s. For timing, each run lasts 30 minutes and records all sample counts, hardware, configuration, and p95. A physical sensor's accuracy is assessed only after Q-01 supplies the selected sensor's units and tolerance; it cannot be marked passed in this draft.

## 4. Test cases

Each group below states its fixture. Steps start from a clean test database and spool unless stated otherwise. `count(key)` means the number of `Envelope` and matching `Reading` rows for the given `(origin_id, message_id)`; record both counts. For each case, save console output, relevant log and SQL extract, timing trace if applicable, and a verdict linked to its ID. A blocked prerequisite stays **Blocked**, never **Pass**.

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-001.1 | REQ-01, C2-C5: outage delivery | 1. Start approved field/Hub, `ACK_STORED`, one fixture sample. 2. Admit and record ID/time. 3. Cut link for 600 s; restore. 4. Check receipt, SQL and spool. | Verified `STORED` before admission+3,600 s; count(key)=1/1; spool=0. | Not Run |
| TC-001.2 | REQ-01: lost first receipt | 1. Admit one sample. 2. Drop first Hub `STORED`; restore path. 3. Wait for retry; inspect ID, SQL, spool. | Same ID retried; one row; next verified `STORED`; spool=0 before deadline. | Not Run |
| TC-001.3 | REQ-01: deadline edge | 1. Admit sample with test clock. 2. Hold link until exactly deadline. 3. Restore and inspect status, spool, SQL. | `EXPIRED`, no later send; no success claim. Record any Hub copy separately. | Not Run |
| TC-002.1 | REQ-02, C5: identical retry | 1. Provision origin/sensor. 2. Deliver identical signed envelope three times. 3. Query key and receipts. | One envelope/reading; each arrival yields `STORED`. | Not Run |
| TC-002.2 | REQ-02: changed duplicate | 1. Store fixture. 2. Change payload but reuse origin and ID; resend. 3. Compare stored bytes and receipt. | No overwrite or new row; signed `FAILED`, not `STORED`. | Not Run |
| TC-002.3 | REQ-02: concurrent retry | 1. Send same envelope from two test sessions concurrently. 2. Wait for both outcomes; query key. | One committed copy; both receive `STORED`; no partial reading. | Not Run |
| TC-003.1 | REQ-03, C3/C5: unknown sender | 1. Remove sender from trust table. 2. Send signed fixture. 3. Inspect Node log and SQL. | Local `UNAUTHORIZED`; no remote reply; count(key)=0/0. | Not Run |
| TC-003.2 | REQ-03: bad signature | 1. Provision approved sender. 2. Flip one signed byte; send. 3. Inspect log and SQL. | Packet dropped without reply; count(key)=0/0. | Not Run |
| TC-003.3 | REQ-03: origin mismatch | 1. Sign with trusted identity. 2. Set envelope origin to another approved origin; send. 3. Inspect log and SQL. | Unauthorized, no remote reply; count(key)=0/0. | Not Run |
| TC-010.1 | NFR-02, C3: signed ingress | 1. Send valid trusted packet; record accepted event. 2. Alter signature and resend with new ID. 3. Query SQL. | Valid packet enters Hub; altered packet does not; zero altered-ID rows. | Not Run |
| TC-010.2 | NFR-02: key permission | 1. Set private-key file to mode 0600; start Node. 2. Restart with group-readable mode 0640. | First start succeeds; second refuses startup and names permission fault. | Not Run |
| TC-010.3 | NFR-02: loopback-only RPC | 1. Start with `127.0.0.1:4401`. 2. Retry with `0.0.0.0:4401`; probe bind. | Loopback starts; wildcard setting is rejected; no remote listener. | Not Run |
| TC-012.1 | NFR-04, C3/C4: TCP exact bound | 1. Generate signed wrappers of 383 and 384 B. 2. Publish both over TCP. | 383 B accepted for sizing; 384 B rejected before send; no fragment. | Not Run |
| TC-012.2 | NFR-04: LoRa exact bound | 1. Use pinned encoder/profile to make final frames of 255 and 256 B. 2. Submit both. | 255 B passes sizing; 256 B rejected before radio send; no fragment. | Not Run |
| TC-012.3 | NFR-04: wrapper overhead | 1. Set largest permitted LoRa wrapper `L=255-H`. 2. Add 1 B or increase name/receipt overhead; encode again. | Admission rejects any final frame >255 B even if raw payload looks small. | Not Run |
| TC-013.1 | NFR-05, C3/C5: timed load | 1. Run 30 min at reference field load and desktop Hub load. 2. Capture every admission/commit duration. 3. Compute nearest-rank p95. | Each p95 <1 s; report counts and environment. | Not Run |
| TC-013.2 | NFR-05, C1: read timeout | 1. Make `sim-env` return at 4.9 s, then block past 5 s. 2. Observe Edge next tick. | First read completes <=5 s; blocked read times out <=5 s; no catch-up burst. | Not Run |
| TC-013.3 | NFR-05, C3: retry spacing | 1. Blackhole receipts for one admitted ID. 2. Capture send timestamps through 3 retries. 3. Compare gaps. | Every retry starts >=30 s after prior send; no attempt at/after expiry. | Not Run |
| TC-016.1 | NFR-08, C3: crash after admission | 1. Admit fixture and save manifest. 2. Kill Node before send; restart. 3. Compare ID, bytes, deadline. | 100% of unexpired admitted data restored unchanged. | Not Run |
| TC-016.2 | NFR-08: crash before admission | 1. Stop process between temp write and durable commit. 2. Restart and inspect response and spool. | No success response for incomplete write; temp record discarded or quarantined. | Not Run |
| TC-016.3 | NFR-08: capacity and board fault | 1. Fill 256 admitted slots; attempt 257th. 2. Power-cycle board and recover. 3. Repeat with invalid RTC. | No eviction; 257th gets `QUEUE_FULL`; 256 unchanged records return; bad RTC pauses admission/replay. | Not Run |
| TC-004 | REQ-04, C6: config validation | 1. Hash valid and `missing-driver` TOML. 2. Run `validate --platform linux` on both. 3. Rehash. | Valid: exit 0/zero errors; invalid: nonzero/names driver; both hashes unchanged. | Not Run |
| TC-005 | REQ-05, C1/C6: driver list | 1. Build with `sim-env`. 2. Run Builder and Edge `drivers`. 3. Compare with registry. | Every registered driver appears exactly once, including `sim-env`. | Not Run |
| TC-006 | REQ-06, C1/C5: new sensor | 1. Save protocol-file hashes. 2. Add one driver, decoder, and Sensor row. 3. Send fixture and compare hashes. | Reading stored and decoded; envelope version stays 1; protocol hashes unchanged. | Not Run |
| TC-007 | REQ-07, C6: atomic split | 1. Hash old output folder. 2. Attempt split with bad config, held lock, then unwritable target. 3. Inspect old/new folders. | Each fails nonzero; old folder unchanged; no partial published new folder. | Not Run |
| TC-008 | REQ-08, C2/C3/C5: stale health | 1. Stop Edge heartbeat for 15 s. 2. Resume; then miss two Hub disk polls. 3. Query `HEALTH`. | Sensor and disk become stale with reason at respective limits; recovery restores current state. | Not Run |
| TC-014 | NFR-06: shared vectors | 1. Run same version-1 envelope vectors in Rust Linux and ESP32 builds and Java 21 Hub. 2. Compare outcomes. | All targets accept/reject the same vectors; no Java-on-board claim. | Not Run |
| TC-015 | NFR-07, C4: radio serialization | 1. Queue three data packets and one receipt. 2. Log each start/end under approved profile. | No overlap; every next start >=1 s after prior end and respects profile guard. | Not Run |
| TC-017 | NFR-09, C6: first-time repair | 1. Give three outside classmates `missing-driver` and only Builder output. 2. Time independent first attempts. 3. Validate corrected files. | At least 2 of 3 achieve valid config within 5 min without team help. | Not Run |

## 5. Test environment

**Development:** Linux host running Ubuntu 24.04 LTS, Rust toolchain and Java 21, SQLite via Xerial JDBC, Reticulum over loopback TCP, `sim-env` fixture, and disposable keys/database/spool. Pin and record exact package, toolchain, and OS patch versions in the run manifest before execution; the documents specify Java 21 but do not supply the other installed revisions. There is no browser interface. The Builder commands and SQL queries are the operator interface.

**Staging:** Two Linux hosts or isolated processes with one Hub and 10 simulated field Nodes. Seed 30 sensors, a 60-second schedule, a 256-record queue per field Node, an approved identity map, a fixed fixture payload, and one 600-second blocked link. Use a controllable clock, network cut, process kill, disk-full fixture, and SQL read-only inspection. Reset fixtures between cases. Do not reuse production identities.

**Pilot:** One owned Heltec WiFi LoRa 32 V4.3 ESP32-S3, SX1262, selected test sensor, DS3231 RTC and battery, plus a second approved LoRa endpoint once Q-02 is resolved; the Hub remains Linux. Record firmware hash, LittleFS partition, encoder revision, carrier overhead `H`, actual frame lengths, radio region/frequency/power approval, and test-site conditions. Until the endpoint and profile are verified, radio cases are **Blocked**. A board reset/power interruption is performed only with the test spool. Record three repeated known-input sensor trials and the selected sensor's manufacturer tolerance when Q-01 closes.

## 6. Pass and fail criteria

A case **Passes** only when every expected result in its row is supported by saved evidence and every linked Section 3 threshold is met. A wrong row count, changed stored bytes, unauthorized insert, premature `STORED`, lost admitted record, out-of-budget packet, or measured threshold miss is a **Fail**. A missing board, radio profile, fixture, outside tester, or log is **Blocked** or **Not Run**; neither is a pass. Timing calculations include all observations, not a selected subset. An expiry and a signed `FAILED` are recorded as the intended terminal states in their fault tests, never counted as delivered readings.

The desktop plan passes when all seven Must groups pass on Linux, all applicable Should cases pass, and the advisor accepts the story walkthrough. Field release additionally requires the board-specific TC-012, TC-014, TC-015 and TC-016 checks, an approved radio profile, and the selected sensor trial. REQ-08 remains a Could item: a failure is logged and prioritized but does not waive any Must or safety gate. Any unresolved critical or high defect touching integrity, trust, durability, packet limits, or required timing blocks release. A changed threshold requires an approved requirements/specification revision and a repeated test; it is not silently relaxed.

## 7. Test schedule

The dates below are the Assignment 8 internal gates, not confirmed course deadlines. Owners keep a case log with build revision, command, data, verdict, defect ID, and evidence path. Reviews occur before the next gate.

| Milestone | Test activity and layer | Owner | Evidence |
| --- | --- | --- | --- |
| M1, Nov 6, 2026 | Lock vectors, keys, sensor/board inventory, profile and course dates; unit fixtures | Jacob (C3), Sujal (C1/C6), Yatharth (C5) | Reviewed fixture manifest and open-question log |
| M2, Nov 20, 2026 | Unit/integration: TC-016 Linux spool, TC-013 read/admission, TC-004 Builder | Jacob, Sujal, Yatharth | Unit output, spool diff, CLI hashes |
| M3, Dec 5, 2026 | Desktop system: TC-001/002/003/010, TCP TC-012, TC-007 | Jacob and Yatharth; Sujal reviews | Receipt/SQL/spool traces, fault logs |
| M4-M5, Jan 22-Feb 5, 2027 | Board unit/integration: C1 sensor, shared vectors, power cycle and RTC | Sujal and Jacob; Yatharth checks Hub | Firmware hash, sensor trials, recovery manifest |
| M6-M7, Feb 26-Mar 12, 2027 | Radio bounds/pacing, 600 s outage, backlog and timed load | Jacob (C4), Sujal (bounds), Yatharth (Hub) | Encoded frames, airtime trace, timing CSV |
| M8, Apr 2, 2027 | Full system and stakeholder acceptance, including three outside Builder testers | Sujal (C1/C6), Yatharth (C2/C5), Jacob (C3/C4) | Story sign-off, usability sheets, defect list |
| M9, Apr 23, 2027 | Regression, release review and final demonstration | All three; Jeffrey Gundler reviews | Tagged build, test summary, advisor notes |

## 8. Definition of done

**For a feature:** the owner links its requirement and design section; checks the normal, boundary, and failure path; runs repeatable tests on the relevant target; saves raw evidence and hashes; reviews the result with another member; updates user-facing setup or fault documentation; and closes or explicitly records every defect. A test marked Not Run or Blocked keeps the feature open. For board features, the power, clock, packet, and approved-radio checks also apply.

**For the project:** all Must cases pass on the release targets; applicable Should and safety checks pass; the five user stories and six published acceptance checks have evidence; no critical or high release-blocking defect remains; the requirements-to-case matrix and change log match this plan; a clean build and repeat run reproduce the results; the operator guide and final report link the evidence; and the advisor reviews the demonstration. The team records sign-off by Jacob, Sujal, and Yatharth. This draft has no execution results or sign-offs yet.

**Source baseline:** `Requirements_Document.md` (v1.0), `Technical_Specification.md` (v1.1, traceability matrix; requirement baseline v1.0), `User_Stories.md` (AC-01.1-03 and AC-02.1-03), `documents/sd1/Design_Diagrams/D2_Detailed_Design.md` (EC-01-60 and budgets), and `Planning/Assignment_8_Plan.md` (M1-M9). The attached Assignment 10 prompt supplies the deliverable structure; it is not test evidence.
