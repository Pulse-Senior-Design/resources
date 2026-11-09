# Pulse: Ethics and Responsible-Use Statement

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj. **Date:** November 9, 2026.\
**Documentation lead:** Yatharth Bajaj. **Status:** Team review draft.

D2 defines the target; code defines current controls. Proposed rules require member review. Jacob checks C3/C4; Sujal checks C1/C6; Yatharth checks C2/C5. No component review is claimed. The repository lacks Week 9/10 submissions. This statement uses D1's schema and stack table, D2, and the constraints essay. The [audit record](Ethics/Audit_Record.md) identifies revisions and limits. The PDF embeds the full registers and audit files as attachments.

## Privacy summary

Device names and times can reveal farm operations. Current `sim-env` readings contain simulated temperature and humidity. Code provides no consent prompt or deletion job. Peer authentication does not prove consent.

**Proposed consent:** Before real collection, explain fields, readers, risks, retention, and deletion to the farm operator. Obtain written permission for named sensors and dates. Explain withdrawal. Obtain separate permission before publication. Use synthetic data for public demonstrations.

The [privacy register](Ethics/Privacy_Register.md) supplies 133 field-level rows, including every protocol scalar, configuration, logs, and D2 additions. The summary covers I1-I9. P means proposed written permission. A means required processes, the owner, and an approved technician. Host controls must enforce A.

| Data | Source | Purpose | Consent | Store | Access | Retain |
|---|---|---|---|---|---|---|
| Signal | I1 | Measure | P | RAM | A | Call |
| Reading | I2 | Value | P | Q/H | A | Q/H |
| Sensor ID | I2/I3 | Identify | P | Q/H | A | Q/H |
| Encoding | I2/I3 | Decode | P | Q/H | A | Q/H |
| Message ID | I3 | Deduplicate | P | Q/H | A | Q/H |
| Origin ID | I3 | Identify | P | Q/H | A | Q/H |
| Sample time | I3 | Date | P | Q/H | A | Q/H |
| Versions | I3/I5 | Check | P | Q | A | Q |
| Sender hash | I5 | Verify | P | Q/H | A | Q/H |
| Signature | I5 | Verify | P | Q | A | Q |
| Receipt | I5/I6 | Confirm | P | RAM/L | A | Q/L |
| Arrival time | I7 | Date | P | H | A | H |
| Health/error | I3/I6 | Diagnose | P | RAM/L | A | L |
| Config | I8/I9 | Configure | P | Files | A | Closure |
| Private key | Setup | Sign | P | Key file | Owner | Closure |

Q means the Node queue. Current RAM data ends on receipt, expiry, retry exhaustion, or process exit. D2 adds durable files. H means local SQLite, including WAL/SHM. Current rows remain indefinitely. D2 requires at least 3,600 seconds after receipt for duplicate checks. The proposed maximum is 30 days; an operator deletes older rows transactionally. L means host logs. Current retention depends on host settings; the proposed maximum is seven days. Exclude payloads and keys. These limits have no automatic enforcement today.

**Proposed closure:** Stop services. Obtain permission for any owner export. Delete database, WAL/SHM, queue, quarantine, logs, exports, configuration, and private identities. Revoke peer trust. Record the check. File deletion does not prove flash erasure. Apply the same rule to external copies.

D0-D2 contain no runtime upload interface. No record identifies a field removed for privacy. Presentation sites request Google Fonts; that provider receives request metadata. Live hosting and log settings remain unchecked.

## Security summary

**Default credentials:** Pulse uses provisioned identities, not a shared password. Unix key generation uses random bytes, exclusive creation, and mode 0600. Startup rejects missing or malformed keys. Loading does not check existing permissions. The non-Unix writer lacks explicit owner-only controls. Example systemd units omit `User=`.

**Unauthenticated endpoints:** Configuration rejects non-loopback RPC binding. However, local clients have no credential check or expiring token. Remote checks bind signatures to trusted identities, origins, services, and the expected receipt peer. The example TCP carrier listens on all addresses at port 4242; its firewall needs review.

Pulse uses Protobuf and Reticulum, with no HTTPS API. Reticulum addresses encrypted packets; Pulse signs payloads. This audit does not establish complete transport confidentiality. SQLite and queues lack application encryption at rest. Keys have no automatic rotation. Delivery expiry is 3,600 seconds, not a credential lifetime. Frame and queue limits exist; RPC has no per-client request rate limit. Radio pacing does not provide one.

**Secrets in source control:** Five credential patterns and a filename check cover all locally reachable history in five repositories: 125 commit entries and 852 blob entries. Nine matches appear in eight historical `monorepo` blobs. They include old service credentials and an example token. All matched paths are absent at HEAD. Live use and rotation remain unknown. Other repositories show no pattern matches. This task makes no rotation or history rewrite.

| Self-audit question | Answer |
|---|---|
| Shared default password? | No current Pulse password; historical candidates need investigation. |
| Remote authentication? | Signature, origin, service, and receipt-peer checks exist. |
| Local authentication? | No client credential; isolate the host before field use. |
| Secret storage? | Separate key file; check permissions and host access. |
| HTTPS/rate limiting? | No HTTP API; no RPC request rate limit. |
| History clean? | No; candidates remain in history. |
| Tests pass? | 38 Rust tests pass; one reference-daemon test stays ignored. Java/hardware checks do not run. |

Proposed field-release checks require a service account, protected directories, firewall review, credential resolution, abuse tests, and deletion evidence. These remain open controls. ACM principles 1.2 and 2.5 require visible missing data and failure results. Safety-critical irrigation needs separate validation.

## Licensing summary

The [Pulse license](../monorepo/LICENSE) remains proprietary for authorized course use. Its identifier is LicenseRef-Pulse-Proprietary. The separate pitch template uses MIT. Third-party terms retain their force.

The [NOTICE register](NOTICE.md) supplies the full tables: 191 Rust entries, 402 website entries, 57 Java catalog entries, seven direct Bazel modules, and assets/tools. Each dependency row gives a version, SPDX expression, type, obligation, and source. Catalog presence does not prove runtime use.

| Item | Version | License | Type and obligation |
|---|---|---|---|
| Tokio | 1.53.1 | MIT | Permissive; keep notice |
| prost | 0.13.5 | Apache-2.0 | Permissive; keep license/notices |
| ed25519-dalek | 3.0.0 | BSD-3-Clause | Permissive; keep notice |
| reticulum-sdk | 2.3.4 | MIT | Permissive; keep notice |
| protobuf-java | 4.32.1 | BSD-3-Clause | Permissive; keep notice |
| sqlite-jdbc | 3.49.1.0 | Apache-2.0 AND BSD-2-Clause | Keep both notices |
| Gson | 2.13.1 | Apache-2.0 | Permissive; tests today |
| serialport | 4.10.1 | MPL-2.0 | File copyleft; covered source duties |
| JUnit | 4.13.2 | EPL-1.0 | Copyleft; test-tool source duties |
| Site fonts | Unpinned | OFL-1.1 | Font copyleft; keep terms |

The proposed decision retains dependencies and selects a permissive OR branch where available. MPL-covered files keep MPL terms and source duties. LGPL/EPL catalog and website build packages need review if a release includes them. Proprietary terms cannot remove these rights. The audit checks [SPDX identifiers](https://spdx.org/licenses/) and [Mozilla's MPL guidance](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).

Compatibility depends on notices and source duties. Maven transitive packages, container OS packages, unpinned document tools, and uncertain artwork authorship remain open checks. The audit cannot confirm every shipped artifact. Block distribution of unresolved bundles. ACM principle 1.5 requires credit for outside work.

## Attribution list

[NOTICE.md](NOTICE.md) contains the same complete list, source URLs, authors, and license duties. Runtime sources include [Tokio](https://github.com/tokio-rs/tokio), [prost](https://github.com/tokio-rs/prost), [ed25519-dalek](https://github.com/dalek-cryptography/curve25519-dalek), [Reticulum SDK](https://github.com/ReticulaLabs/reticulum-sdk), [Protobuf](https://github.com/protocolbuffers/protobuf), and [Xerial](https://github.com/xerial/sqlite-jdbc).

Simulated readings use a sensor-ID seed and tick counter. Protocol vectors contain synthetic messages. No outside farm dataset or named tutorial adaptation appears in the records. Members must check unrecorded copying. Font credits name IBM, JetBrains, and the Space Grotesk authors. The pitch uses Lucide icons and declares Radix icons. Logo and diagram authorship needs confirmation. No outside image enters this PDF.

ACM principles 1.4 and 1.6 support plain instructions, explicit units, visible faults, and limited collection. Check instructions with users who have limited connectivity. The constraints addendum records these proposed concerns; it claims no user tests.

## AI-use disclosure

> "Generative AI tools may be used for drafting and code assistance but not for the design decisions or written analysis that are assessed in this course."

The assignment supplies this quote. No syllabus copy or complete class column definitions appears in the repository. The labels below remain provisional.

| Tool | Used by | Task | Column | How verified |
|---|---|---|---|---|
| Codex | Jacob | Source checks, audit commands, metadata, PDF build | Generally OK | Revisions, scan data, test log, PDF check |
| Codex | Jacob | Draft safeguards, license judgments, and ethics analysis | Not a substitute for | AI draft identified; members must independently complete assessed analysis under course policy |
| Not supplied | Jacob | Earlier uses unreported | Unclassified | Member must supply facts |
| Not supplied | Sujal | Personal uses unreported | Unclassified | Member must supply facts |
| Not supplied | Yatharth | Personal uses unreported | Unclassified | Member must supply facts |

No member review or course-policy clearance is claimed. This remains a review draft until members resolve these entries and check the analysis. Jacob reports that all members authorize typed signatures. The confirmation below concerns the existing design, not this new AI-drafted analysis.

**Jacob Cohen (authorized typed signature):** I confirm that the existing architecture, data model, priorities, and design rationale are the team's own.

**Sujal Choukse (authorized typed signature):** I confirm that the existing architecture, data model, priorities, and design rationale are the team's own.

**Yatharth Bajaj (authorized typed signature):** I confirm that the existing architecture, data model, priorities, and design rationale are the team's own.
