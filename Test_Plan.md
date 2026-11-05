# Pulse Test Plan

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj\
**Advisor:** Jeffrey Gundler\
**Course:** CS Senior Design I, Test Plan\
**Version:** 1.0, November 4, 2026\
**Test lead:** Sujal Choukse\
**Requirements baseline:** Pulse Requirements Document 1.0 and Technical Specification 1.1

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 1.0 | 2026-11-04 | First version. Each component owner wrote the cases for that component. The technical specification matrix now lists the sub-case IDs (version 1.1). | All team members |

## 1. Scope

**This cycle** is the Pulse release from M1 (November 6, 2026) to M9 (April 23, 2027). Desktop tests over Reticulum and TCP run first. Board and LoRa tests start after M4.

**In scope:**

| Req ID | Priority | Components | Test cases |
| --- | --- | --- | --- |
| REQ-01 | Must | C2, C3, C4, C5 | TC-001.1 to TC-001.5 |
| REQ-02 | Must | C5, SQLite schema | TC-002.1 to TC-002.3 |
| REQ-03 | Must | C3 ingress, C4 | TC-003.1 to TC-003.3 |
| NFR-02 | Must | C3, C4, C6 | TC-010.1 to TC-010.4 |
| NFR-04 | Must | C3, C4 | TC-012.1 to TC-012.3 |
| NFR-05 | Must | C1, C2, C3, C5 | TC-013.1 to TC-013.4 |
| NFR-08 | Must | C3 spool | TC-016.1 to TC-016.4 |
| REQ-04, REQ-05, REQ-07 | Should | C6 | TC-004.1, TC-004.2, TC-005.1, TC-007.1, TC-007.2 |
| REQ-06 | Should | C1, C5 decoder | TC-006.1 |
| NFR-06 | Should | C2, C3 (Rust), C5 (Java) | TC-014.1, TC-014.2 |
| NFR-07 | Should | C4 radio scheduler | TC-015.1 |
| NFR-09 | Should | C6 output | TC-017.1 |
| CON-01, CON-02, CON-05 | Constraint | Cost ledger, hardware, C4, C6 | TC-009.1, TC-018.1, TC-011.1 |

**Out of scope:**

| Item | Reason |
| --- | --- |
| REQ-08 health reports (TC-008) | Could priority. We test it only if the Must and Should cases pass by M7. The ID stays reserved. |
| Won't items (Requirements Section 7): more than one Hub, UDP, fragmentation, dashboard and alerts, backups, runtime plugins, live reload, over-the-air updates, unused decoders | Not in this release. |
| NFR-01, NFR-03; key rotation (EC-37) | Withdrawn (TC-009.1 and TC-011.1 cover CON-01 and CON-05). Key rotation is manual. |
| Samples that the Edge holds before admission | A known limitation. An Edge restart can lose them (Requirements Section 6). |
| LoRa results before the second endpoint exists | Only one board has LoRa (CON-02, Q-02). TC-012.3 and TC-015.1 stay Blocked until then. |
| Third-party code: Reticulum, SQLite and Xerial JDBC, the Ed25519 library, Protobuf (prost, protobuf-java), Tokio, LittleFS, ESP-IDF | We trust their own test suites. We test only how Pulse uses them. |

## 2. Verification and Validation Strategy

**Verification** checks that we build the product right against the specification. The team verifies every Must requirement, plus REQ-04, REQ-05, REQ-07, NFR-06, and NFR-07, with scripted tests. Each component owner writes and runs the cases for that component, and a second member reviews the result.

**Validation** checks that we build the right product for the stakeholders. Three classmates from outside the team validate NFR-09 as new deployment engineers. The advisor validates REQ-06 in a live demonstration and REQ-01 at the M8 acceptance review, and signs off on the AC-01.x and AC-02.x evidence.

| Layer | Approx. count | Coverage focus |
| --- | --- | --- |
| Unit | 80 | Envelope and name rules, spool, deadlines, signatures, Builder validator, decoders, packet budget |
| Integration | 25 | Edge to Node RPC, Node to Hub, Hub to SQLite, Builder output to startup |
| System | 30 | The Section 4 cases on the staging and pilot benches |
| Acceptance | 8 | AC-01.1 to AC-01.3, AC-02.1 to AC-02.3, NFR-09 walkthrough, REQ-06 demonstration |

**Hardware variables, tolerance, and trials.**

| Variable | Metric | Tolerance | Trials |
| --- | --- | --- | --- |
| Outage length (10 min, 61 min) | Final status, Hub row count | Timer error of 1 s or less | 3 per length |
| Kill or power cut point (before, after admission) | Records recovered unchanged | None: 100% match | 20 on Linux, 10 on the board |
| DS3231 clock | Drift against Hub UTC | 2 ppm (about 0.2 s per day) | Daily check for 7 days |
| Radio gap | Send end to next send start | 10 ms log resolution | One drain of 183 records |

## 3. Success Criteria

| Metric | Target threshold | How it is measured | Req ID |
| --- | --- | --- | --- |
| Outage delivery | `STORED` within 3,600 s of admission after a 10-minute outage; 1 Hub row; 0 spool records | Status log, row count, spool count | REQ-01 |
| Commit before receipt | 0 `STORED` receipts while the Hub commit fails | Status log, row count | REQ-01 |
| Duplicates | 1 row and 3 `STORED` after 3 sends; changed copy never stored | Row count, payload SHA-256 | REQ-02 |
| Unapproved senders | 0 rows for each of 3 faults | Row count, Hub Node log | REQ-03 |
| Key file, RPC bind | Mode 600; 0 non-loopback listeners | `stat -c %a`, `ss -ltnp` | NFR-02 |
| Packet limits | Accept 383 B TCP and 255 B LoRa; reject 1 byte over | Exact-size test packets | NFR-04 |
| Admission latency | p95 < 1 s at the reference load | Node timing log, 30 min | NFR-05 |
| Hub commit latency | p95 < 1 s at 10 Nodes, 30 sensors, 0.5 samples/s | Hub timing log, 30 min | NFR-05 |
| Sensor read limit | `DriverError` at 5 s or less; schedule continues | Edge log timestamps | NFR-05 |
| Retry spacing | 30 s or more between sends of one delivery | Node send log | NFR-05 |
| Restart recovery | 100% of unexpired admitted records, same ID, bytes, and deadline | Spool dump `diff` | NFR-08 |
| Queue capacity | 256 accepted; record 257 gets `QUEUE_FULL`; 0 evicted | Spool count | NFR-08 |
| Builder checks | Exit 0 for the valid sample, nonzero for each invalid one; input SHA-256 unchanged | Exit code, `sha256sum` | REQ-04 |
| Driver list | `sim-env` appears exactly 1 time | Line count | REQ-05 |
| Protocol stability | 0 changed lines in envelope v1 and transport `.proto` files | `git diff --stat` | REQ-06 |
| Output folder | Complete new folder, or previous folder SHA-256 unchanged | `sha256sum` | REQ-07 |
| Shared vectors | 100% of vector files pass on each target | Test runner summary | NFR-06 |
| Radio pacing | 1 transmission at a time; gap of 1 s or more | Radio scheduler log | NFR-07 |
| Config fix time | 2 of 3 new testers fix it in 5 minutes or less on the first try | Stopwatch, observer sheet | NFR-09 |
| Equipment cost | $200 or less in total | Cost ledger | CON-01 |

The p95 is the value at rank ceil(0.95 × n) of the sorted results. No result is excluded. Admission time runs from the start of `PUBLISH` to the acceptance response. Commit time runs from the Hub store call to the end of the transaction. Both use the host's monotonic clock.

## 4. Test Cases

Each ID is the technical specification matrix ID plus a sub-number. Every Status is Not Run, because the code is not written yet. Section 5 lists the tools and fixtures. **(edge)** marks a D2 edge case or a failure. Before each case, reset the spool, the link, and `hub.db`.

**REQ-01, delivery after an outage.** Owner: Jacob Cohen (C3, C4), with Yatharth Bajaj (C5).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-001.1 | Sample queued during a 10-minute outage. REQ-01, AC-01.1 | 1. Start the bench with `linux-valid.toml`. 2. Run `link-cut.sh`. 3. Run `pulse-testkit publish` and note the ID. 4. Wait 600 s. 5. Run `link-restore.sh`. 6. Wait 120 s. 7. Check the status log, `count-envelope.sh <id>`, and `pulse-node spool count`. | `STORED` within 3,600 s of admission. Count is 1. Spool count is 0. | Not Run |
| TC-001.2 | **(edge)** Lost `STORED` receipt. REQ-01, EC-18, EC-26 | 1. Start the Hub Node with `--test-drop-receipts 1`. 2. Publish one sample. 3. Wait 60 s. 4. Check the send log and the row count. | A second send 30 s or more after the first. Second receipt is `STORED`. Count is 1. Spool count is 0. | Not Run |
| TC-001.3 | **(edge)** Outage longer than the window. REQ-01, EC-13, EC-14 | 1. Cut the link. 2. Publish one sample. 3. Wait 3,660 s. 4. Restore the link and wait 120 s. 5. Check the status log and the spool. | `EXPIRED` at 3,600 s after admission, within 1 s. No send after the deadline. Spool count is 0. Never `STORED`. | Not Run |
| TC-001.4 | **(edge)** The Hub commit fails. REQ-01, EC-28 | 1. Start the Hub with `--test-fail-commit`. 2. Publish one sample. 3. Wait 60 s and check the receipts, row count, and spool. 4. Restart the Hub without the flag. 5. Wait 120 s and check again. | Step 3: no receipt, count 0, sample still in the spool. Step 5: `STORED`, count 1, spool count 0. | Not Run |
| TC-001.5 | **(edge)** Permanent rejection. REQ-01, EC-27, EC-57 | 1. Publish a sample for sensor `soil-9`, which has no `Sensor` row. 2. Wait 60 s. 3. Check the status log, the row count, and the send log. | A signed `FAILED` from the Hub Node. Never `STORED`. Count and spool count are 0. No later sends. | Not Run |

**REQ-02, one envelope per key.** Owner: Yatharth Bajaj (C5).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-002.1 | Same envelope sent three times. REQ-02, AC-01.2 | 1. Start the Hub with a fresh copy of `hub.db`. 2. Run `pulse-testkit replay --file vectors/envelope-v1/valid-1.bin --times 3`. 3. Run `count-envelope.sh` for its ID. | Three `STORED` receipts. Count is 1. | Not Run |
| TC-002.2 | **(edge)** Changed copy with the same key. REQ-02, EC-17, EC-57 | 1. Do TC-002.1. 2. Record the SHA-256 of the stored payload. 3. Replay `valid-1-changed.bin` (same key, one payload byte changed). 4. Record the SHA-256 again. | A signed `FAILED` and a duplicate-conflict log line. No `STORED`. Count is 1. Both SHA-256 values match. | Not Run |
| TC-002.3 | **(edge)** Concurrent identical retries. REQ-02, EC-26 | 1. Start the Hub with a fresh copy of `hub.db`. 2. Run `pulse-testkit replay --file valid-1.bin --times 2 --parallel`. 3. Count rows. | Both copies get `STORED`. Count is 1. No `SQLITE_BUSY` error reaches the Node. | Not Run |

**REQ-03, zero rows from unapproved senders.** Owner: Jacob Cohen (C3).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-003.1 | **(edge)** Unknown identity. REQ-03, AC-01.3, EC-19 | 1. Record the `Envelope` row count. 2. Run `pulse-testkit forge --key rogue-01.key --origin field-01`. 3. Wait 10 s. 4. Count rows and search the Hub Node log. | Row count does not change. One `UNAUTHORIZED` log line. No reply. | Not Run |
| TC-003.2 | **(edge)** Bad signature. REQ-03, EC-38 | 1. Record the row count. 2. Run `pulse-testkit forge --key field-01.key --flip-signature-byte 0`. 3. Wait 10 s. 4. Count rows and search the log. | Same as TC-003.1. | Not Run |
| TC-003.3 | **(edge)** Wrong origin for the sender. REQ-03, EC-38 | 1. Record the row count. 2. Run `pulse-testkit forge --key field-02.key --origin field-01`. 3. Wait 10 s. 4. Count rows and search the log. | Same as TC-003.1. | Not Run |

**NFR-02, security checks.** Owner: Jacob Cohen (C3), with Sujal Choukse (C6).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-010.1 | Key file permissions. NFR-02 | 1. Provision `field-01` with a new key. 2. Run `stat -c %a` on the key file. 3. Run `chmod 644` on it. 4. Start the Node. | Step 2 prints `600`. In step 4, the Node exits nonzero and logs the key file path. | Not Run |
| TC-010.2 | **(edge)** Non-loopback RPC address. NFR-02, EC-59 | 1. Set `rpc_bind = "0.0.0.0:4401"` in `node.toml`. 2. Run `pulse-builder validate`. 3. Start the Node with the same file. 4. Run `ss -ltnp`. | Builder exits 1 and names `rpc_bind`. The Node exits nonzero. Nothing listens on port 4401. | Not Run |
| TC-010.3 | **(edge)** Missing key file. NFR-02, EC-39 | 1. Move the key file to another folder. 2. Start the Node. 3. List the key folder. | The Node exits nonzero with a missing-key error. No new key file exists. | Not Run |
| TC-010.4 | **(edge)** Forged `STORED` receipt. NFR-02, REQ-01 | 1. Cut the link and publish one sample. 2. Run `pulse-testkit forge-receipt --key rogue-01.key --status STORED <id>`. 3. Repeat with `field-02.key` (trusted, not the Hub). 4. Dump the spool. | Neither receipt completes the delivery. The record keeps its ID, bytes, and deadline. | Not Run |

**NFR-04, packet limits.** Owner: Sujal Choukse (C4 tests, T17).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-012.1 | TCP wrapper at 383 bytes. NFR-04 | 1. Run `pulse-testkit publish --wrapper-bytes 383`. 2. Check the publish response and the Hub row count. | The publish is accepted. `STORED` within 60 s. Count goes up by 1. | Not Run |
| TC-012.2 | **(edge)** TCP wrapper at 384 bytes. NFR-04, EC-06, EC-20 | 1. Run `pulse-testkit publish --wrapper-bytes 384`. 2. Run `pulse-node spool count`. | `INVALID_MESSAGE` (oversize). Spool count is 0. No packet leaves the host. | Not Run |
| TC-012.3 | **(edge)** LoRa payload at 255 and 256 bytes. NFR-04, EC-20 | 1. On the pilot bench, publish with `--radio-bytes 255`. 2. Publish with `--radio-bytes 256`. 3. Check the radio log. | The 255-byte payload is sent as one frame. The 256-byte payload is rejected as `Oversize` and never sent. | Not Run |

**NFR-05, timing.** Owner: Jacob Cohen (C3), with Yatharth Bajaj (C5) and Sujal Choukse (C1).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-013.1 | Admission p95 at the reference load. NFR-05 | 1. Start the bench with 3 `sim-env` sensors at 60 s. 2. Run for 30 minutes. 3. Run `p95.sh node-timing.csv admission`. | p95 < 1,000 ms over 90 samples or more. | Not Run |
| TC-013.2 | Hub commit p95 at 10 Nodes. NFR-05 | 1. Run `pulse-testkit load --nodes 10 --sensors 3 --rate 0.5 --minutes 30`. 2. Run `p95.sh hub-timing.csv commit`. | p95 < 1,000 ms over 900 commits or more. | Not Run |
| TC-013.3 | **(edge)** Sensor read hangs. NFR-05, EC-02 | 1. Set the `sim-env` option `read_delay_ms = 6000`. 2. Run the Edge for 3 minutes. 3. Read the Edge log. | Each read ends with `DriverError` at 5 s or less. The next tick runs on time. No sample is published. | Not Run |
| TC-013.4 | **(edge)** Retry spacing during an outage. NFR-05, EC-18 | 1. Cut the link. 2. Publish one sample. 3. Wait 5 minutes. 4. Run `gaps.sh node-send.log <id>`. | Every gap between sends of this delivery is 30 s or more. | Not Run |

**NFR-08, durable admission.** Owner: Jacob Cohen (C3 spool).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-016.1 | Kill after admission. NFR-08, EC-15 | 1. Cut the link. 2. Publish 50 samples. 3. Save `pulse-node spool dump` to `before.txt`. 4. `kill -9` the Node and start it. 5. Save the dump to `after.txt` and `diff` the files. | No difference: same 50 IDs, bytes, and deadlines. | Not Run |
| TC-016.2 | **(edge)** Kill during admission. NFR-08, EC-15 | 1. Start the Node with `--test-crash-after fsync-temp`. 2. Publish one sample. 3. Start the Node again. 4. Let the Edge retry. 5. Restore the link and count rows. | No partial record after restart. The Edge retries the same message ID. Count is 1. | Not Run |
| TC-016.3 | **(edge)** Queue full. NFR-08, EC-12 | 1. Cut the link. 2. Publish 257 samples. 3. Run `pulse-node spool count`. | 1 to 256 are accepted. 257 gets `QUEUE_FULL`. Spool count is 256, with the first 256 IDs. | Not Run |
| TC-016.4 | **(edge)** Board power cut and bad clock. NFR-08, EC-54 | 1. On the pilot board, publish 20 samples with the link cut. 2. Pull power. 3. Restore power and dump the spool. 4. Remove the DS3231 and restart. | Step 3 shows all 20 records unchanged. In step 4, the Node reports a clock fault and does not admit or replay. | Not Run |

**Should requirements and constraints.** Owners: Sujal Choukse (C1, C6), Yatharth Bajaj (C2, C5).

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-004.1 | Valid Linux config. REQ-04, AC-02.1 | 1. Run `sha256sum linux-valid.toml`. 2. Run `pulse-builder validate --config linux-valid.toml --platform linux`. 3. Run `sha256sum` again. | Exit 0. Zero errors. Same hash. | Not Run |
| TC-004.2 | **(edge)** Each invalid sample. REQ-04, AC-02.3, EC-30, EC-31, EC-33, EC-45 | 1. For each file in `invalid/`, record its hash and run `validate`. 2. Record the hash again. | Every exit status is nonzero. Each report names the bad field. Every hash is the same. | Not Run |
| TC-005.1 | Driver list. REQ-05, AC-02.2, EC-34 | 1. Run `pulse-edge drivers`. 2. Run `pulse-builder drivers`. 3. Count the lines that equal `sim-env`. | `sim-env` appears 1 time in each list. The two lists are the same. | Not Run |
| TC-006.1 | Add a second sensor. REQ-06 | 1. Add a `sim-soil` driver, its decoder, and one `Sensor` row. 2. Run `git diff --stat proto/`. 3. Publish one reading from it. | `git diff` shows no change in `proto/`. The Hub stores the reading with the new decoder. | Not Run |
| TC-007.1 | Output folder written. REQ-07 | 1. Run `pulse-builder split --config linux-valid.toml --platform linux --out out-new`. 2. List `out-new`. | Exit 0. The folder holds exactly `node.toml`, `edge.toml`, and `hub.flags`. | Not Run |
| TC-007.2 | **(edge)** Failed split. REQ-07, EC-32, EC-35 | 1. Record hashes of `out-old`. 2. Run `split` with an invalid file. 3. Run two `split` commands to one target at the same time. 4. Run `split` to a read-only folder. 5. Hash `out-old` again. | Each failure exits 1. One writer in step 3 succeeds. No partial folder. Same `out-old` hashes. | Not Run |
| TC-014.1 | Shared vectors on Linux. NFR-06 | 1. Run `cargo test --test vectors`. 2. Run `./gradlew test --tests VectorTest`. | Both runs pass 100% of the files in `vectors/envelope-v1/`. | Not Run |
| TC-014.2 | **(edge)** Shared vectors on the ESP32-S3. NFR-06 | 1. Flash the vector test build. 2. Read the serial summary. | All vector files pass, including the 16-sample and 17-sample cases (EC-25). | Not Run |
| TC-015.1 | Radio pacing during a backlog. NFR-07, EC-58 | 1. On the pilot bench, queue 183 records with the link cut. 2. Restore the link. 3. Run `gaps.sh radio.log`. | No two sends overlap. Every gap is 1 s or more. | Not Run |
| TC-017.1 | Fix the missing-driver sample. NFR-09, AC-02.3 | 1. Give a tester `missing-driver.toml` and the Builder only. 2. Start the stopwatch. 3. Stop it when `validate` exits 0. 4. Repeat with two more testers. | 2 of 3 testers finish in 5 minutes or less on the first try. | Not Run |
| TC-011.1 | **(edge)** Battery device set to forward. CON-05 | 1. Set `power = "battery"` and `forward = true`. 2. Run `validate`. 3. On the pilot bench, send traffic for another device through a valid battery board. | Step 2 exits 1 and names `forward`. In step 3, the board forwards 0 packets. | Not Run |
| TC-009.1 | Equipment cost. CON-01 | 1. Total the cost ledger at M1 and M6. | Total is $200 or less. | Not Run |
| TC-018.1 | Hardware inventory. CON-02 | 1. Check each board, sensor, and DS3231 against the inventory at M1. | Each item is present and works. | Not Run |

## 5. Test Environment

| Item | Development | Staging (desktop bench) | Pilot (board bench) |
| --- | --- | --- | --- |
| Hosts | Each member's laptop | Two Linux hosts: field host and Hub host, on one switch | Heltec WiFi LoRa 32 V4.3 field board, second LoRa endpoint (Q-02), Hub laptop |
| Operating system | macOS or Linux. No browser: Pulse has no web interface. | Ubuntu 24.04 LTS | ESP-IDF on the board; Ubuntu 24.04 LTS on the Hub |
| Software | Rust 1.98.1, OpenJDK 21.0.12, Pandoc 3.11 | Same, plus Reticulum (TCP port 4242), Xerial SQLite JDBC, systemd | Same Hub software; firmware built from the same commit |
| Sensors | `sim-env` | `sim-env`, 3 per Node | First real sensor (Q-01), DS3231 RTC |
| Network | Loopback | 1 Gb/s LAN; outages with `iptables` on port 4242 | LoRa on the bench, under 2 m apart; settings from Q-04 |

**Seeded test data** (in `tests/fixtures/`):

- `linux-valid.toml`: origin `field-01`, sensor `soil-1`, Hub `hub-01`, queue size 256.
- `missing-driver.toml` and `invalid/`: one fault per file (zero sensors, 65-character name, port 0, unknown field, remote bind).
- `hub.db` from `D1_Hub_Schema.sql`, with origins `field-01` to `field-10`, 3 sensors each, zero `Envelope` rows, and their keys in the trust table. `rogue-01.key` is not in it.
- `vectors/envelope-v1/`: shared Protobuf files, including `valid-1.bin` and `valid-1-changed.bin`.

**Test tools** (built with T1 to T9): `pulse-testkit` (publish, replay, forge, forge-receipt, load); `link-cut.sh` and `link-restore.sh` (block and unblock TCP port 4242 in both directions on the field host, and close open sessions); `count-envelope.sh` (runs `SELECT COUNT(*) FROM Envelope WHERE origin_id='field-01' AND message_id=?`); `p95.sh`; and `gaps.sh`. The `--test-*` flags exist only in test builds. We pin the Reticulum, Xerial JDBC, and ESP-IDF versions at M1.

## 6. Pass and Fail Criteria

**A test case passes** when every expected result holds and each value meets its Section 3 threshold, in every trial (Section 2). It **fails** when any result or value misses. It is **Blocked** when its environment does not exist, such as the second LoRa endpoint. A timing case can run again once, only after a logged environment fault. Each run records the commit, environment, date, and tester.

**Defect severity.** Severity 1: a lost admitted record, a duplicate row, a row from an unapproved sender, or `STORED` before the commit. Severity 2: any other Must failure. Severity 3: a Should or constraint failure.

**The plan passes** at M8 when every Must case (TC-001 to TC-003, TC-010, TC-012, TC-013, TC-016) passes, at least 90% of the Should and constraint cases pass with a logged defect and fix date for each failure, no Severity 1 or 2 defect is open, TC-017.1 meets 2 of 3 testers, and the advisor signs the acceptance evidence. If we ship the LoRa or battery setup, TC-011.1, TC-012.3, and TC-015.1 must pass; the 90% rule does not cover them.

**The plan fails** if a Must case fails or is Blocked at M8, or if a Severity 1 defect is open at M9.

## 7. Test Schedule

Data-integrity cases run first (REQ-02, NFR-08, REQ-01, REQ-03), then security, limits, timing, and board work.

| Milestone | Test activity | Owner | Evidence |
| --- | --- | --- | --- |
| M1, 2026-11-06 | Review the fixtures. Run TC-009.1 and TC-018.1. | Sujal Choukse | Cost ledger, checklist |
| M2, 2026-11-20 | Spool and Hub store unit and integration tests. TC-002.x, TC-016.1 to TC-016.3. | Jacob Cohen, Yatharth Bajaj | CI log, `diff` files |
| M3, 2026-12-05 | System tests on staging: TC-001.x, TC-003.x, TC-010.x, TC-012.1, TC-012.2, TC-004.x, TC-005.1, TC-007.x, Builder part of TC-011.1, TC-014.1. | All, by component | Run sheet, logs |
| M4, 2027-01-22 | Board unit tests. TC-014.2, TC-006.1. | Jacob Cohen, Sujal Choukse | Serial log, `git diff` |
| M5, 2027-02-05 | Board durability: TC-016.4. Timing: TC-013.x. | Jacob Cohen, Yatharth Bajaj | Timing CSV, p95 report |
| M6, 2027-02-26 | Radio system tests: TC-012.3, TC-015.1, board part of TC-011.1. | Sujal Choukse | Radio log, gap report |
| M7, 2027-03-12 | Full regression. REQ-08 only if time remains. | Sujal Choukse | Regression report |
| M8, 2027-04-02 | Acceptance: TC-017.1, AC-01.x and AC-02.x with the advisor, REQ-06 demonstration. | Sujal Choukse, advisor | Observer sheets, signed acceptance |
| M9, 2027-04-23 | Final demonstration on the tagged release. | Yatharth Bajaj | Release tag, video |

## 8. Definition of Done

| Item | Feature is done when | Project is done when |
| --- | --- | --- |
| Tests | [ ] Unit tests pass in CI, and its Section 4 cases pass. | [ ] The Section 6 plan conditions hold on the release tag. |
| Review, sign-off | [ ] A second member approved the code and its log fields. The owner marks it done in the matrix. | [ ] The test lead approved the final regression report. The advisor and all members sign off. |
| Documentation | [ ] The specification and notes match the code. | [ ] The guide, report, and results are committed. |
| Open defects | [ ] No Severity 1 or 2 defect is open. | [ ] Only listed Severity 3 defects are open. |
