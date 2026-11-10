# Pulse: Ethics and Responsible-Use Statement

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj. **Date:** November 10, 2026.\
**Documentation lead:** Yatharth Bajaj.

D2 and team decisions define the design. Jacob owns C3/C4 review; Sujal owns C1/C6; Yatharth owns C2/C5. Completed reviews are not claimed. Available references are [D1's schema and stack, sections 2 and 4](documents/sd1/Design_Diagrams/D1_Detailed_Design.md), [D2](documents/sd1/Design_Diagrams/D2_Detailed_Design.md), and the [constraints essay](documents/sd1/assignments/assignment-3/Constraints_Essay.md). No Week 9/10 files appear in the repository. The [audit record](Ethics/Audit_Record.md) separates implementation evidence from requirements.

## Privacy summary

The team collects only simulated readings. The `sim-env` driver produces temperature and humidity from a sensor-ID seed and tick counter. No real farm data or participant records enter collection. Device names and times must not identify real farms or people.

**Consent:** Farm-data consent does not apply to simulated collection. Real collection lies outside this project's scope. No field removal for privacy is recorded. D0-D2 contain no runtime upload interface.

The PDF attachments contain the [133-row privacy register](Ethics/Privacy_Register.md) and full license tables. S means simulated collection; farm-data consent does not apply. A means required processes, the owner, and an authorized technician on the dedicated host.

| Data | Source | Purpose | Consent | Store | Access | Retain |
|---|---|---|---|---|---|---|
| Signal | I1 | Measure | S | RAM | A | Call |
| Reading | I2 | Value | S | Q/H | A | Q/H |
| Sensor ID | I2/I3 | Identify | S | Q/H | A | Q/H |
| Encoding | I2/I3 | Decode | S | Q/H | A | Q/H |
| Message ID | I3 | Deduplicate | S | Q/H | A | Q/H |
| Origin ID | I3 | Identify | S | Q/H | A | Q/H |
| Sample time | I3 | Date | S | Q/H | A | Q/H |
| Versions | I3/I5 | Check | S | Q | A | Q |
| Sender hash | I5 | Verify | S | Q/H | A | Q/H |
| Signature | I5 | Verify | S | Q | A | Q |
| Receipt | I5/I6 | Confirm | S | RAM/L | A | Q/L |
| Arrival time | I7 | Date | S | H | A | H |
| Health/error | I3/I6 | Diagnose | S | RAM/L | A | L |
| Config | I8/I9 | Configure | S | Files | A | Closure |
| Private key | Setup | Sign | S | Key file | Owner | Closure |

Q means the Node queue; D2 requires durable files until storage, permanent rejection, or expiry. H means SQLite, including WAL/SHM. The required automatic job runs daily and after every test. It transactionally deletes readings older than 30 days after Hub receipt. Keep duplicate keys for at least 3,600 seconds after receipt. L means logs; delete entries older than seven days. Exclude payloads and private keys. Sujal owns cleanup and responds to failures. Ages are cleanup thresholds; deletion occurs at the next job run. These are approved design requirements, not claims of tested automation.

**Closure:** Stop services. Delete all generated readings, database/WAL/SHM, queue, quarantine, logs, exports, runtime configuration, and private keys. Revoke trust. Check all hosts and external copies. Record completion without copying deleted data. Keep source code and synthetic test-vector definitions. No generated test-data archive remains. File deletion does not prove flash erasure.

The separate presentation sites request Google Fonts; the provider receives request metadata. Their live hosting and log settings remain unchecked. The simulated-only statement concerns sensor collection.

## Security summary

**Default credentials:** Provision a separate random identity per device; use no shared default password. Keep private identities outside configuration and Git. D2 requires owner-only files; Unix generation uses mode 0600. Check permissions and service accounts before use. Deployed settings remain unverified.

**Unauthenticated endpoints:** Retain D2's dedicated host, trusted processes, and loopback-only local RPC. Exclude untrusted users and workloads. Loopback blocks other hosts; it does not authenticate local processes. There is no local token or token lifetime. Remote checks bind signatures to trusted identities, origins, services, and the expected receipt peer.

Pulse uses Protobuf and Reticulum, with no HTTPS API. Reticulum addresses encrypted packets; Pulse adds signatures. Storage encryption and complete transport confidentiality are not established by this audit. Keys have no automatic rotation. The 3,600-second delivery expiry is not a credential lifetime. Frame/queue limits and D2 radio pacing bound work; no per-client RPC request rate limit is established. Restrict the separate TCP carrier's network exposure.

**Secrets in source control:** The November 9 audit checks all local refs in five repositories: 125 commit entries and 852 blob entries. Five credential patterns and a filename check find nine matches in eight historical monorepo blobs. They include old service credentials and an example token. The matched paths are absent at the audited HEAD. The team does not know whether the candidates ever protect live services. Their validity and rotation remain unresolved. No rotation or history rewrite is claimed. A zero count in the other repositories does not prove absence of secrets.

| Self-audit question | Answer |
|---|---|
| Shared default password? | No current Pulse password; historical candidates remain unresolved. |
| Remote authentication? | Signature, origin, service, and receipt-peer checks. |
| Local authentication? | Dedicated host, trusted processes, loopback; no client token. |
| Secret storage? | Separate owner-only key file; deployment check required. |
| HTTPS/rate limiting? | No HTTP API; no per-client RPC rate limit established. |
| History clean? | No. Historical candidates remain reachable. |
| Tests pass? | November 9: 38 Rust tests pass; one reference-daemon test stays ignored. No Java/hardware run. |

This statement records controls and gaps; it does not claim completed repairs. ACM principles 1.2 and 2.5 support visible loss and failure results. The simulated prototype does not establish suitability for safety-critical irrigation.

## Licensing summary

The [Pulse license](../monorepo/LICENSE) remains proprietary for authorized course use: LicenseRef-Pulse-Proprietary. The separate pitch template uses MIT. Neither license replaces third-party rights.

[NOTICE.md](NOTICE.md) lists 657 dependency entries: 191 Rust, 402 website, 57 Java catalog, and seven direct Bazel modules. Each row gives name, version, SPDX expression, type, obligation, and source. The assets table adds datasets, fonts, icons, and tools. Catalog presence does not prove runtime use.

| Item | Version | License | Type and obligation |
|---|---|---|---|
| Tokio | 1.53.1 | MIT | Permissive; keep notice |
| prost | 0.13.5 | Apache-2.0 | Permissive; keep license/notices |
| ed25519-dalek | 3.0.0 | BSD-3-Clause | Permissive; keep notice |
| reticulum-sdk | 2.3.4 | MIT | Permissive; keep notice |
| protobuf-java | 4.32.1 | BSD-3-Clause | Permissive; keep notice |
| sqlite-jdbc | 3.49.1.0 | Apache-2.0 AND BSD-2-Clause | Keep both notices |
| Gson | 2.13.1 | Apache-2.0 | Permissive; tests today |
| serialport | 4.10.1 | MPL-2.0 | File copyleft; covered-source duties |
| JUnit | 4.13.2 | EPL-1.0 | Copyleft; test-tool source duties |
| Site fonts | Unpinned | OFL-1.1 | Font copyleft; keep terms |

Retain existing dependencies and select a permissive OR branch where available. Preserve MPL-covered files and their source duties. Review LGPL/EPL catalog and website build packages before distributing them. Proprietary terms cannot remove those rights. The register uses [SPDX identifiers](https://spdx.org/licenses/) and [Mozilla's MPL guidance](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).

Compatibility depends on the recorded obligations. A blanket compatibility confirmation is not supported: Maven transitive packages, container packages, unpinned document tools, and uncertain artwork ownership remain unresolved. Do not distribute unresolved bundles. This statement preserves those limits instead of inventing clearance. ACM principle 1.5 requires credit for outside work.

## Attribution list

The same full list appears in [NOTICE.md](NOTICE.md), including source URLs, authors, licenses, and restrictions. Runtime sources include [Tokio](https://github.com/tokio-rs/tokio), [prost](https://github.com/tokio-rs/prost), [ed25519-dalek](https://github.com/dalek-cryptography/curve25519-dalek), [Reticulum SDK](https://github.com/ReticulaLabs/reticulum-sdk), [Protobuf](https://github.com/protocolbuffers/protobuf), and [Xerial](https://github.com/xerial/sqlite-jdbc).

Readings and protocol vectors are synthetic, not field observations; Pulse's course terms govern the team's material. No outside farm dataset or named tutorial adaptation appears in reviewed records. Unrecorded copying remains a member check. Fonts credit IBM, JetBrains, and the Space Grotesk authors. The pitch uses Lucide and declares Radix icons. Individual logo/diagram authorship remains unconfirmed. No outside image enters this PDF.

ACM principles 1.4 and 1.6 support plain labels, explicit units, visible faults, and limited collection. The constraints addendum records the simulated scope, retention decisions, and local trust model. No user testing is claimed.

## AI-use disclosure

> "Generative AI tools may be used for drafting and code assistance but not for the design decisions or written analysis that are assessed in this course."

Column labels follow the assignment; the full class framework is unavailable.

| Tool | Used by | Task | Column | How verified |
|---|---|---|---|---|
| Codex | Jacob Cohen | Topic research | Generally OK | Jacob checks sources and confirms information. |
| Codex; Claude | Sujal Choukse | Topic research | Generally OK | Sujal checks sources and confirms information. |
| Codex; Claude; Aside Browser | Yatharth Bajaj | Topic research | Generally OK | Yatharth checks sources and confirms information. |
| Codex | Jacob Cohen | Source audit, package checks, PDF work | Generally OK | Revision records, scan data, test log, and PDF checks. |
| Codex | Jacob Cohen | Draft safeguards, license judgments, and ethics analysis | Not a substitute for | Team decisions recorded; independent review remains required. |

Component owners must independently review the analysis. Jacob reports authority for all typed signatures; completed reviews are not claimed.

**Jacob Cohen (authorized typed signature):** I confirm that the architecture, data model, priorities, and design rationale are the team's own.

**Sujal Choukse (authorized typed signature):** I confirm that the architecture, data model, priorities, and design rationale are the team's own.

**Yatharth Bajaj (authorized typed signature):** I confirm that the architecture, data model, priorities, and design rationale are the team's own.
