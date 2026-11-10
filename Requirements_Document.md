# Pulse Requirements Document

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj\
**Advisor:** Jeffrey Gundler\
**Course:** CS Senior Design I, Assignment 9\
**Version:** 1.0, October 30, 2026

## 1. Version and Change Log

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 0.1 | 2026-10-29 | Wrote the purpose and scope, stakeholders, and glossary. | Sujal Choukse |
| 0.2 | 2026-10-29 | Wrote the functional and non-functional requirements and the MoSCoW summary. | Yatharth Bajaj |
| 0.3 | 2026-10-30 | Wrote the inherited constraints and the assumptions and open questions. | Jacob Cohen |
| 1.0 | 2026-10-30 | Withdrew NFR-01 and NFR-03 (they repeated CON-01 and CON-05). Set REQ-01 to a 10-minute outage. Gave NFR-09 a 5-minute limit and a 2-of-3 pass rate. Split NFR-06 into Rust and Java test targets. Added the `FAILED` outcome to the delivery rule. | All team members |

## 2. Purpose and Scope

Pulse collects sensor readings on farms where internet and power are unreliable. A field device reads its sensors, holds the readings while the link is down, and sends them to a local Hub when the link comes back. The Hub stores each reading once and confirms the save.

Once the field Node accepts a reading, it keeps that reading until one of three things happens: the Hub confirms that it is stored, the Hub sends a verified permanent `FAILED` receipt, or the 3,600-second delivery window runs out. Only a `STORED` receipt counts as success. `FAILED` and `EXPIRED` are never success.

**In scope for this release:**

- One Hub per field Node.
- Sensors added through a fixed driver and decoder contract.
- Persistent device identities, signed packets, trusted peers, and duplicate checks.
- A durable delivery queue with a fixed size, retries, and clear final results.
- A Linux desktop setup over Reticulum and TCP first, then an ESP32-S3 LoRa field device.
- A local SQLite database and command-line tools for setup and fault checks.

**Reference load.** The design uses three sensors per field Node, one sample per sensor every 60 seconds, and a 3,600-second window. That needs at least 183 queue records, so the queue holds 256. The 3,600 seconds covers the outage, the send, the database commit, and the receipt. If the outage uses the whole window, the reading expires.

## 3. Stakeholders and User Goals

| Type | Stakeholder | Goal | Source |
| --- | --- | --- | --- |
| Primary | Farm operations manager | Get queued readings at the Hub after an outage, before they expire. | US-01 |
| Primary | Field technician | Keep accepted samples until the Hub stores them. | US-02, UC-01 |
| Secondary | Deployment engineer | Catch a bad device configuration before installation. | US-03, UC-02 |
| Secondary | Sensor integration developer | Add a new sensor without changing the transport protocol. | US-04 |
| Secondary | Support technician | Find delivery, sensor, clock, and disk faults. | Stakeholder map |
| Hidden | Farm data steward | Accept data only from approved devices. | US-05 |
| Hidden | Downstream analytics operator | Get one record per reading, with no duplicates. | Stakeholder map, AC-01.2 |
| Hidden | Radio compliance authority | Keep radio use inside the legal settings. | Stakeholder map |

## 4. Glossary

| Term | Meaning |
| --- | --- |
| Farm operations manager | Person who uses the readings to make irrigation decisions. |
| Field technician | Person who installs and services field devices. |
| Deployment engineer | Person who prepares and checks device configurations. |
| Sensor integration developer | Person who writes a sensor driver and its matching decoder. |
| Support technician | Person who finds and fixes runtime faults. |
| Farm data steward | Person responsible for which devices may add data. |
| Downstream analytics operator | Person who uses the stored readings for analysis. |
| Radio compliance authority | Body that sets the legal radio limits, such as frequency and power. |
| C1 Sensor Driver | Code that reads one sensor and returns its payload bytes. |
| C2 Edge | Program that runs the sample schedule and builds envelopes. |
| C3 Node | Program that queues, signs, sends, and retries deliveries. |
| C4 Transport Adapter | Code that connects the Node to a carrier (TCP or LoRa). |
| C5 Hub | Program that checks and stores readings in the database. |
| C6 Builder | Command-line tool that checks a device configuration and writes the runtime config files. |
| Field device | The board in the field that runs Edge and Node. |
| Origin | The configured name of a field device, tied to one approved identity. |
| Sample | One sensor reading plus the name of its encoding. |
| Envelope | One message that holds an ID, an origin, a collection time, and 1 to 16 samples. |
| Admission | The moment the Node has saved a delivery to disk and accepts responsibility for it. |
| Spool | The Node's on-disk queue of admitted deliveries. |
| Receipt | A signed status message sent back to the field Node. |
| `STORED` | Receipt that says the Hub committed the envelope, or already had an identical copy. |
| `FAILED` | Receipt that says the Hub will never accept this envelope. Not success. |
| `EXPIRED` | Result when the window ends with no `STORED` receipt. Not success. |
| Trust table | List of approved identities and what each one may send. |
| Reticulum | The network layer that carries signed packets over TCP or LoRa. |
| LoRa | Long-range, low-power radio. The board uses an SX1262 radio chip. |
| RTC | Real-time clock. D2 uses a battery-backed DS3231. |
| RPC | Remote procedure call. Local programs call the Node through it. |
| p95 | The value that 95% of measurements are below. |
| MoSCoW | Must, Should, Could, Won't priority labels. |

## 5. Functional Requirements

| ID | Requirement | MoSCoW | Source story | Verification |
| --- | --- | --- | --- | --- |
| REQ-01 | The system shall deliver a sample queued during a 10-minute link outage, so that the field Node gets `STORED` within 3,600 seconds of admission, the Hub holds exactly one row for it, and the field queue holds zero copies. | Must | US-01, US-02, AC-01.1 | Test: cut the link, wait 10 minutes, restore it, then check the receipt, the database, and the queue. |
| REQ-02 | The system shall store exactly one envelope when the same origin and message ID arrive three times, return `STORED` each time, and reject a copy with changed content without overwriting the first one. | Must | US-02, AC-01.2 | Test: send one envelope three times, then send a changed copy with the same key. |
| REQ-03 | The system shall add zero Hub rows for a message from an unknown identity, with a bad signature, or with an origin that does not match its sender. | Must | US-05, AC-01.3 | Test: one case for each of the three faults; check the Hub Node log and the row count. |
| REQ-04 | The system shall return exit status 0 and zero errors for the valid Linux sample configuration, return a nonzero status for each invalid sample, and leave every input file unchanged. | Should | US-03, AC-02.1, AC-02.3 | Test: run valid and invalid samples and compare file hashes before and after. |
| REQ-05 | The system shall list each driver in the build exactly once in the `drivers` command output, including `sim-env`. | Should | US-03, AC-02.2 | Test: compare the command output with the build's driver list. |
| REQ-06 | The system shall accept one new sensor through a new driver, a matching decoder, and one Sensor row, with no change to envelope version 1 or the transport messages. | Should | US-04 | Demonstration: add a second driver and compare the protocol files before and after. |
| REQ-07 | The system shall write `node.toml`, `edge.toml`, and `hub.flags` as one complete output folder only after validation passes, and shall leave the previous folder unchanged if validation, locking, or writing fails. | Should | US-03 | Test: force a validation error, a second writer, and a write error; check both folders. |
| REQ-08 | The system shall report queue, sensor, Edge connection, clock, and Hub disk health, mark sensor health stale after 15 seconds without a heartbeat, and mark disk health stale after two missed one-minute reports. | Could | Stakeholder map (support technician), US-02 | Test: stop each report and check that the status changes to stale with a reason. |

## 6. Non-Functional Requirements

| ID | Category | Requirement | MoSCoW | Source story | Verification |
| --- | --- | --- | --- | --- | --- |
| NFR-01 | Withdrawn | Withdrawn. It repeated the $200 budget. See CON-01. | n/a | n/a | n/a |
| NFR-02 | Security | The system shall check the signature and trust table entry of every remote packet before it reaches the Hub, keep private key files readable by the owner only (mode 0600), and refuse to start a local RPC service on any address other than loopback. | Must | US-05 | Test: tampered packet, unknown key, wrong file mode, and a non-loopback bind setting. |
| NFR-03 | Withdrawn | Withdrawn. It repeated the battery forwarding rule. See CON-05. | n/a | n/a | n/a |
| NFR-04 | Capacity | The system shall reject a TCP packet wrapper over 383 bytes and a LoRa radio payload over 255 bytes after encoding, with no fragmentation. | Must | US-01, US-02 | Test: one packet at the exact limit and one packet one byte over. |
| NFR-05 | Performance | The system shall keep admission p95 under 1 second at the reference load and Hub commit p95 under 1 second at 10 Nodes and 30 sensors (0.5 samples per second), finish each sensor read in 5 seconds, and space retries at least 30 seconds apart. | Must | US-01, US-02 | Measure: 30-minute timed run at each load; record the p95 values. |
| NFR-06 | Portability | The system shall pass the same envelope version 1 test vectors in the Rust components on Linux and on the ESP32-S3 build, and in the Java Hub on Linux. | Should | US-03, US-04 | Test: run the shared vector files in the Rust tests on both targets and in the Java Hub tests on Linux. |
| NFR-07 | Radio limits | The system shall send only one transmission at a time on each radio and wait at least 1 second after each transmission before it starts the next one. | Should | US-01 | Measure: log the send start and end times while a backlog drains. |
| NFR-08 | Reliability | The system shall save each delivery to disk before it reports admission, recover after a restart 100% of the unexpired admitted records with the same ID, bytes, and deadline, and never drop accepted records to make room, up to 256 records. | Must | US-02 | Test: kill the process before and after admission, then compare the records. |
| NFR-09 | Usability | The system shall let a deployment engineer who has never seen the configuration file find and fix the bad driver in the missing-driver sample within 5 minutes, using only the Builder output. At least 2 of 3 testers shall succeed on the first attempt. | Should | US-03, AC-02.3 | Timed walkthrough with three classmates from outside the team. |

**Test conditions.** The field load is three sensors per Node, one sample every 60 seconds, and one Hub. The desktop Hub load is 10 Nodes, 30 sensors, and 0.5 samples per second. Each timing test records the run length, the sample count, the hardware, and the configuration. NFR-08 covers admitted records only. A sample that the Edge holds in memory before admission can be lost if the Edge restarts.

## 7. MoSCoW Summary

**Must:** REQ-01, REQ-02, REQ-03, NFR-02, NFR-04, NFR-05, NFR-08.
**Should:** REQ-04, REQ-05, REQ-06, REQ-07, NFR-06, NFR-07, NFR-09.
**Could:** REQ-08 (health reports).

**Won't (this release):**

- More than one Hub, or failover between Hubs.
- A separate UDP adapter.
- Packet fragmentation or LoRa long-packet mode.
- A dashboard or an external alert service.
- Automatic backups or disaster recovery.
- Loading sensor plugins at runtime.
- Reloading configuration while running.
- Over-the-air firmware updates.
- Extra decoder formats that no sensor uses.

A Should label does not let us skip a safety check. If we ship the LoRa or battery setup, its packet, airtime, and power rules must pass.

## 8. Inherited Constraints

| ID | Constraint | Essay area |
| --- | --- | --- |
| CON-01 | Equipment spending is capped at $200, shared by the three team members. | Economic |
| CON-02 | The prototype reuses the three ESP32-S3 boards we own. Only one has LoRa (Heltec WiFi LoRa 32 V4.3). The first release uses one test sensor. | Economic |
| CON-03 | Devices use persistent private keys, trusted peers, signed packets, loopback-only local RPC, and Hub duplicate checks. We accept the extra CPU and energy cost. | Security |
| CON-04 | Readings must survive outages, because missing water data hurts irrigation decisions. | Social |
| CON-05 | Battery devices never forward other devices' traffic. Only powered relays forward. We accept weaker routing where a farm has no powered relay. | Environmental |

## 9. Assumptions and Open Questions

| ID | Assumption or question | Notes | Owner | Due |
| --- | --- | --- | --- | --- |
| A-01 | One Hub per farm is enough for this release. | D2 supports one Hub. | Jacob Cohen | 2026-11-06 |
| A-02 | Processes on the same machine as the Node are trusted. | Local RPC is loopback only; it has no login. | Jacob Cohen | 2026-11-06 |
| A-03 | The Hub host has steady power. | Only field devices run on battery. | Yatharth Bajaj | 2026-11-06 |
| Q-01 | Which real sensor and decoder come first? | Tests use `sim-env` until we choose. | Sujal Choukse | 2026-11-06 |
| Q-02 | Do we have a second LoRa endpoint and a DS3231, and do they fit the $200 cap? | Checked at the M1 gate with the cost ledger. | Sujal Choukse | 2026-11-06 |
| Q-03 | Does the farm need a powered relay? | Open since the first advisor meeting. | Jacob Cohen | 2026-11-20 |
| Q-04 | Which LoRa frequency plan, power, and settings are approved, and what send rate do they give? | Needed before the radio gate. | Jacob Cohen | 2027-02-26 |
| Q-05 | Do the board power-loss, memory, and RTC tests pass? | The board release waits for these tests. | Jacob Cohen | 2027-02-05 |
| Q-06 | Are the TC IDs in the technical specification the final IDs for the test plan? | The test plan uses the requirement IDs as its columns. | Yatharth Bajaj | 2026-11-06 |
