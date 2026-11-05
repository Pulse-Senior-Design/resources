# Pulse Technical Specification

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj\
**Advisor:** Jeffrey Gundler\
**Course:** CS Senior Design I, Assignment 9\
**Version:** 1.1, November 4, 2026\
**Requirements baseline:** Pulse Requirements Document, version 1.0, October 30, 2026

## 1. Version and Change Log

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 0.1 | 2026-10-29 | Wrote the architecture summary, the C3 and C4 interfaces, message formats, and Node RPC endpoints. | Jacob Cohen |
| 0.2 | 2026-10-29 | Wrote the C1 and C6 interfaces, command-line tools, technology stack, and known constraints. | Sujal Choukse |
| 0.3 | 2026-10-30 | Wrote the C2 and C5 interfaces, database schema, traceability matrix, and advisor review record. | Yatharth Bajaj |
| 1.0 | 2026-10-30 | Marked NFR-01 and NFR-03 withdrawn in the matrix. Set each row's status from the Assignment 8 plan. Added the requirements baseline. Labeled the JSON example. Clarified the expiry and output-folder rules. | All team members |
| 1.1 | 2026-11-04 | Split each Test Case ID into the numbered sub-cases of the [test plan](Test_Plan.md). REQ-08 (TC-008) is out of scope for this cycle. | All team members |

## 2. Architecture Summary

Pulse is a store-and-forward pipeline with six components. The [D0 block diagram](documents/sd1/Design_Diagrams/D0_Block_Diagram.png) shows them, and the [D0 data-flow diagram](documents/sd1/Design_Diagrams/D0_Data_Flow_Diagram.png) shows the interfaces I1 to I9.

The **C1 Sensor Driver** reads a sensor and hands bytes to the **C2 Edge**. The Edge runs the 60-second schedule, builds an envelope, and asks the **C3 Node** to deliver it with `ACK_STORED`. The Node checks the envelope and the packet size, saves it to its spool, and only then tells the Edge it is accepted. The Node signs the packet and sends it through the **C4 Transport Adapter**.

On the Hub side, the receiving Node checks the signature, the trust table, and the origin. It then passes the envelope to the **C5 Hub**. The Hub checks every sample and commits the envelope and its readings to SQLite in one transaction. Only after the commit does it ask the Node to send `STORED`. The field Node checks that the receipt came from the expected peer, removes the delivery from its spool, and reports the result to the Edge. The **C6 Builder** checks the device configuration before deployment and writes the config files for C2, C3, and C5.

**Deployment.** On Linux, the Node, Edge, and Hub are separate programs under systemd. They talk over loopback TCP, and Reticulum over TCP is the carrier. On the ESP32-S3, the Edge and Node run as tasks in one firmware image and talk through fixed-size queues. The radio is LoRa. The Hub always runs on a Linux host.

More detail: [D2 telemetry flow](documents/sd1/Design_Diagrams/D2_Telemetry_Flow.png), [delivery states](documents/sd1/Design_Diagrams/D2_Delivery_States.png), [Builder flow](documents/sd1/Design_Diagrams/D2_Builder_Flow.png), [Hub data model](documents/sd1/Design_Diagrams/D2_Hub_Data_Model.png).

| Component | Owner | Detailed design |
| --- | --- | --- |
| C1 Sensor Driver | Sujal Choukse | D2 Section 2.1 |
| C2 Edge | Yatharth Bajaj | D2 Section 2.2 |
| C3 Node | Jacob Cohen | D1 A1, D2 Section 2.3 |
| C4 Transport Adapter | Jacob Cohen | D2 Section 2.4 |
| C5 Hub | Yatharth Bajaj | D1 A2, D2 Section 2.5 |
| C6 Builder | Sujal Choukse | D2 Section 2.6 |

## 3. Interfaces and Data Formats

### 3.1 Component Boundaries

| ID | From → To | Inputs → Outputs | Format and protocol | Error behavior |
| --- | --- | --- | --- | --- |
| I1 | Sensor → C1 | Physical signal → reading | I2C, UART, or ADC | A read over 5 s or a bad value returns `DriverError`. |
| I2 | C1 → C2 | `sample()` → payload bytes; `encoding()` → decoder name | `SensorDriver` function call | The Edge skips that sample and keeps the schedule. A driver that goes over its size limit is stopped and reported. |
| I3 | C2 ↔ C3 | Publish and health requests ↔ responses and status events | Protobuf `RpcEnvelope`, loopback TCP (Linux); fixed queues (ESP32) | On a full queue, timeout, or lost connection, the Edge keeps the same request and retries it. An invalid or unauthorized publish stops that sensor. |
| I4 | C3 ↔ C4 | Peer and outgoing packet ↔ queue result or incoming packet | `Transport` function call | Returns `UnknownPeer`, `Oversize`, `Busy`, `Closed`, or `Unavailable`. Handing a packet to C4 does not count as delivery. |
| I5 | C4 ↔ C4 | Signed packet → received packet | Reticulum over TCP, or LoRa | Wrong version or oversize packets are rejected. Unknown senders and bad signatures are dropped with no reply. |
| I6 | C3 ↔ C5 | Subscribe and ACK requests ↔ delivery events | Same framing as I3 | The Hub reconnects and subscribes again. An ACK from the wrong owner is rejected. A failed commit never sends `STORED`. |
| I7 | C5 ↔ SQLite | Checked envelope → `STORED`, `DUPLICATE`, or error | JDBC transaction | A failure rolls back the whole envelope. A duplicate with changed content is rejected and the first copy is kept. |
| I8 | Engineer ↔ C6 | TOML file (schema 1) and platform → report and exit status | Command line | Lists every error, exits nonzero, and never changes the input file. |
| I9 | C6 → C2, C3, C5 | Checked config → `node.toml`, `edge.toml`, `hub.flags` | Locked temp folder, then one rename | On failure, the previous output folder stays unchanged. A component with a bad config stops at startup. |

### 3.2 Message Formats

All shared messages are Protobuf. The example below shows a `PulseEnvelope` as JSON for easy reading, with the payload decoded. It is not the exact wire format: standard ProtoJSON writes `bytes` as base64 and 64-bit integers as strings.

```json
{
  "envelope_version": 1,
  "message_id": "6f1c2a7e-3b4d-4e5f-8a9b-0c1d2e3f4a5b",
  "origin_id": "field-01",
  "collected_at_ms": 1788912000000,
  "samples": [
    { "sensor_id": "soil-1", "encoding": "application/json",
      "payload": "{\"moisture\":0.42}" }
  ]
}
```

| Field or type | Rule |
| --- | --- |
| Names (`origin_id`, `sensor_id`) | 1 to 64 characters: letters, digits, `_`, `-`. The name `node` is reserved. |
| `message_id` | Lowercase UUID v4 text (36 characters). It never changes across retries. |
| `samples` | 1 to 16 samples, each with a unique `sensor_id`. |
| `payload` | 1 byte to 256 KiB locally, but the packet limits below are stricter. |
| Times | UTC milliseconds. A `collected_at_ms` of 0 means unknown. |
| `RpcEnvelope` | `protocol_version = 2`, `request_id` (nonzero; the response echoes it), operation, and body. |
| RPC frame (Linux) | 4-byte big-endian length, then 1 byte to 1 MiB of Protobuf. A bad length closes the connection before any memory is reserved for the body. |
| ESP32 queues | 16 requests and 16 replies or events, each 1 KiB at most. |
| `TransportPacket` | `payload`, `sender_identity` (16-byte hash), `signature` (64 bytes). The signed body includes the ACK mode and `delivery_policy_version = 2`. |
| Public identity | 64 bytes, written as 128 hex characters. |
| Packet limits | TCP wrapper: 383 bytes at most. LoRa: the whole encoded radio payload is 255 bytes at most. No fragmentation (NFR-04). |
| `StatusEvent` | `message_id`, `status` (`RECEIVED`, `STORED`, `EXPIRED`, `FAILED`), and `detail`. |

New Protobuf fields use new tag numbers. A peer on a different delivery policy version fails the compatibility check.

### 3.3 Node RPC Endpoints

The Node listens on `127.0.0.1:4401` on Linux. These are RPC operations, not HTTP routes.

| Operation | Caller | Input | Output | Errors |
| --- | --- | --- | --- | --- |
| `PUBLISH` | Edge | Destination, envelope, ACK mode, `want_acceptance` | Response after the spool write, then status events | `INVALID_MESSAGE`, `UNAUTHORIZED`, `QUEUE_FULL`, `SERVICE_UNAVAILABLE`. If acceptance is unclear, the Edge retries the same request. |
| `SUBSCRIBE` | Hub | Service name | Response, then `DeliveryEvent`s | Rejects a bad or reserved name, an unknown caller, or a second subscriber. |
| `ACK` | Hub | Message ID, `STORED` or `FAILED`, detail | Response and a signed receipt to the field Node | Rejects a message the caller does not own or a bad status. `FAILED` detail is an error name of 32 characters at most. A storage error can never be sent as `FAILED`. |
| `HEALTH` | Any local tool | Empty request | Queue, component, sensor, clock, and disk health | `INVALID_MESSAGE` for a bad version or body. |
| `REPORT_SENSOR_HEALTH` | Edge | Up to 16 entries: sensor ID, state, error code (64 characters at most) | Response | `INVALID_MESSAGE`, or `UNAUTHORIZED` from the wrong connection. |
| `REPORT_STORAGE_HEALTH` | Hub | Free and total bytes; `OK`, `WARN`, `CRITICAL`, or `UNKNOWN` | Response | Rejects free greater than total, a bad level, or the wrong sender. |

The Edge reports health at startup, on every change, and every 5 seconds. Sensor health goes stale after 15 seconds. The Hub checks its disk every minute: `WARN` below 10% free and `CRITICAL` below 5%. Disk health goes stale after two missed checks.

### 3.4 Command-Line Tools

| Command | Result |
| --- | --- |
| `pulse-edge run --config edge.toml` | Runs sampling. Exits 0 on a clean stop and 1 on a bad config. |
| `pulse-edge drivers` | Lists each included driver once. |
| `pulse-builder validate --config <file> --platform <target>` | Exits 0 if valid. Otherwise lists the errors and exits 1. The file is not changed. |
| `pulse-builder split --config <file> --platform <target> --out <new-dir>` | Writes one complete folder, or fails and leaves the old one. |
| `pulse-builder drivers` | Lists the drivers in the matching build. |

### 3.5 Hub Database Schema

The full schema is in [D1_Hub_Schema.sql](documents/sd1/Design_Diagrams/D1_Hub_Schema.sql).

| Table | Primary key | Other fields |
| --- | --- | --- |
| `Origin` | `origin_id` | `expected_sender` (16 bytes). Added before the device sends. |
| `Sensor` | (`origin_id`, `sensor_id`) | Foreign key to `Origin`. Added before the device sends. |
| `Envelope` | (`origin_id`, `message_id`) | Version, collection and receipt times, sender, and the bytes used to compare duplicates. |
| `Reading` | (`origin_id`, `message_id`, `sensor_id`) | Encoding and the unchanged payload. Foreign keys to `Envelope` and `Sensor`. |

SQLite runs with `foreign_keys=ON`, `journal_mode=WAL`, `synchronous=FULL`, and a 5,000 ms busy timeout. The Hub keeps duplicate keys for at least 3,600 seconds after receipt.

### 3.6 Delivery and Storage Rules

- The Edge holds at most one unsent sample per sensor and skips missed ticks.
- On Linux, the Node writes a temp file, syncs it, renames it, and syncs the folder before it reports admission. On the ESP32, the spool is a 2 MiB LittleFS partition.
- At startup, the Node checks every stored record, moves corrupt ones aside, and keeps each record's original deadline.
- The queue size follows `C >= sum over sensors of (ceil(3600 / interval) + 1)`. Three sensors at 60 seconds need 183 records. We configure 256.
- One radio scheduler sends the eligible delivery with the earliest deadline first, sends one packet at a time, and waits at least 1 second between packets. If a profile cannot drain the backlog faster than new readings arrive, the Builder rejects it.
- At or after the deadline, the Node reports `EXPIRED` and stops further delivery attempts. `EXPIRED` does not prove the Hub has no copy, because the receipt can be lost.
- The ESP32 gets its time from the DS3231, set to UTC on the bench. If the time is missing or earlier than a stored record's admission time, the Node stops admission and replay.
- Logs never contain payloads or private keys.

## 4. Technology Stack

| Layer | Choice | Why (requirement or constraint) |
| --- | --- | --- |
| Node and Edge | Rust, with Tokio on Linux | Bounded queues and timers for retries and deadlines. REQ-01, NFR-05, NFR-08. |
| Hub | Java 21 | Simple JDBC transactions for storing each envelope once. REQ-02. |
| Messages | Protobuf (prost and protobuf-java) | One schema shared by Rust and Java. REQ-06, NFR-06. |
| Signing | Ed25519 signatures, 16-byte identity hash | Proves which device sent each packet. REQ-03, NFR-02, CON-03. |
| Network | Reticulum: TCP first, then LoRa | Works with no internet service or broker. REQ-01, NFR-04, NFR-07. |
| Database | SQLite through Xerial JDBC, WAL mode | One local writer, atomic commits, no server to run. REQ-02, CON-01, CON-04. |
| Configuration | TOML schema 1 and the Builder command line | Catches errors before deployment. REQ-04, REQ-07, NFR-09. |
| Field storage | File spool on Linux; LittleFS on the ESP32 | Admitted records survive restarts. NFR-08, CON-04. |
| Hardware | ESP32-S3 boards we own (Heltec WiFi LoRa 32 V4.3) and a DS3231 clock | Reuses what we have; a clock is needed for recovery. CON-01, CON-02, NFR-08. |
| Operations | Linux host, systemd, command-line tools, logs | No paid service and no dashboard. CON-01, REQ-08. |

## 5. Known Constraints

| ID | Constraint | What it forces or rules out |
| --- | --- | --- |
| CON-01 | $200 equipment cap, shared by three members | Rules out paid cloud services and any purchase over the cap. The RTC and any second radio must fit the cost ledger. |
| CON-02 | Reuse our boards; only one has LoRa; one test sensor | Forces desktop TCP testing first. We cannot claim LoRa results until a second endpoint exists. |
| CON-03 | Persistent keys, signed packets, trusted peers, loopback RPC, duplicate checks | Rules out unsigned data, throwaway identities, remote access to local RPC, and sending `STORED` before the commit. |
| CON-04 | Readings must survive outages | Forces the durable spool, unchanged retries, and clear final results. Rules out silently dropping data and promising delivery with no time limit. |
| CON-05 | Battery devices never forward | Forces a power-role check in the Builder. Routing is weaker on farms with no powered relay. |

Other limits: one Hub only, no fragmentation, no Java Hub on the ESP32, and no field release until the flash, clock, memory, and radio tests pass.

## 6. Traceability Matrix

**In progress:** work in the current task wave (T1 to T3, due November 6). **Planned:** spring board work.

| Req ID | Description | Design Component (D0/D1/D2) | Status | Test Case |
| ------ | ----------- | --------------------------- | ------ | --------- |
| REQ-01 | Deliver queued sample after an outage | D0 C2-C5; D1 A1, A2; D2 Figures 2-3 | Designed | TC-001.1 to TC-001.5 |
| REQ-02 | One envelope per key; reject changed duplicates | D1 A2, Envelope key; D2 Section 2.5, EC-26 | In progress | TC-002.1 to TC-002.3 |
| REQ-03 | Zero rows from unapproved senders | D1 I5; D2 trust table, EC-19, EC-38 | In progress | TC-003.1 to TC-003.3 |
| REQ-04 | Valid and invalid config checks, file unchanged | D0 C6, I8; D2 Section 2.6, Figure 4 | Designed | TC-004.1, TC-004.2 |
| REQ-05 | List each driver once | D2 C1 registry, C6 `drivers`, EC-34 | Designed | TC-005.1 |
| REQ-06 | Add a sensor with no protocol change | D2 C1 `SensorDriver`; D1 decoder registry, Sensor table | Designed | TC-006.1 |
| REQ-07 | All-or-nothing config output | D2 C6, I9, Figure 4, EC-30 to EC-35 | Designed | TC-007.1, TC-007.2 |
| REQ-08 | Health and stale-state reports | D2 C2, C3, C5 health, EC-56, EC-60 | Designed | TC-008 (deferred) |
| NFR-01 | Withdrawn; see CON-01 | D1 local hosting (same as CON-01) | Designed | TC-009.1 |
| NFR-02 | Signature, key file, and loopback checks | D1 I5; D2 trust table, EC-38, EC-39, EC-59 | In progress | TC-010.1 to TC-010.4 |
| NFR-03 | Withdrawn; see CON-05 | D2 C6 power-role check (same as CON-05) | Designed | TC-011.1 |
| NFR-04 | 383-byte TCP and 255-byte LoRa limits | D2 C3 admission check, C4 frame check, EC-06, EC-20 | Designed | TC-012.1 to TC-012.3 |
| NFR-05 | Latency and timing limits | D1 A1, A2; D2 Section 2.8, EC-02, EC-05, EC-13 | Designed | TC-013.1 to TC-013.4 |
| NFR-06 | Shared test vectors: Rust on Linux and ESP32, Java Hub on Linux | D1 Protobuf contract; D2 ESP32 queues | Planned | TC-014.1, TC-014.2 |
| NFR-07 | One transmission at a time, 1 s gap | D2 C4 radio scheduler, EC-58 | Planned | TC-015.1 |
| NFR-08 | Durable admission and full recovery | D2 C3 spool, Figure 3, EC-15, EC-53, EC-54 | Designed | TC-016.1 to TC-016.4 |
| NFR-09 | Fix a bad config in 5 minutes | D2 C6 validator and driver list, EC-33 | Designed | TC-017.1 |
| CON-01 | $200 budget | D1 local hosting; D2 reused hardware | In progress | TC-009.1 |
| CON-02 | Owned boards, one LoRa board, one sensor | D0 field device; D2 C1, C4 hardware checks | In progress | TC-018.1 |
| CON-03 | Keys, signatures, loopback, duplicate checks | D1 A2, I5; D2 trust table, loopback check | Designed | TC-002.1 to TC-002.3, TC-003.1 to TC-003.3, TC-010.1 to TC-010.4 |
| CON-04 | Keep readings through outages | D1 A1; D2 C2 held sample, C3 spool | Designed | TC-001.1 to TC-001.5, TC-016.1 to TC-016.4 |
| CON-05 | Battery devices do not forward | D2 C6 power-role check, C4 forwarding flag | Designed | TC-011.1 |

## 7. Advisor Review Record

**Date:** October 30, 2026
**Attendees:** Jeffrey Gundler (advisor), Jacob Cohen, Sujal Choukse, Yatharth Bajaj
**Reviewed:** Draft requirements document, draft technical specification, and the traceability matrix.

**Discussion.** We went through the requirement tables, the Must list, and the matrix row by row. Jeffrey approved both documents to move forward with a few minor comments.

**Changes following the review:**

1. NFR-01 and NFR-03 were not really non-functional requirements. They repeated CON-01 and CON-05.\
   Both are now withdrawn, and their IDs stay reserved.
2. REQ-01 said "enough time," which did not define a measurable test condition.\
   It now uses a fixed 10-minute outage.
3. NFR-09 had no number to test against.\
   It now has a 5-minute limit and a pass rate of 2 out of 3 testers.
4. NFR-06 read as if Java had to run on the ESP32.\
   Rust is now tested on Linux and the ESP32-S3, and the Java Hub on Linux only.
5. The delivery rule left out the permanent `FAILED` receipt, and the Must list claimed that nothing accepted is ever lost.\
   `FAILED` is now listed as a final outcome, and the overpromise is gone.
6. The JSON example looked like the real wire format.\
   It is now labeled as a readable example with the payload decoded.
7. Every matrix row was marked Designed, even work that has not started.\
   Each status now follows the Assignment 8 plan.
8. The radio work depends on hardware we have not confirmed yet.\
   We will settle the second LoRa endpoint and the DS3231 at M1 (November 6) and keep testing over TCP until then (Q-02).
9. The p95 limits (NFR-05) and the usability limit (NFR-09) are targets, not measurements.\
   We will measure them for the Week 10 test plan and update the documents if they do not hold.
