# Ethics statement: audit record

Evidence audit: November 9, 2026. Team decision review: November 10, 2026.

## Authority and status

The user requests the assignment and authorizes inspection of all five local repositories.
The user names Yatharth Bajaj as the current documentation lead.
The September contract names Sujal as the earlier documentation owner. This audit does not change that signed contract.
The user authorizes a local commit and reports that all members authorize typed signatures.
Typed names record that reported authority. They do not establish member review of this draft.
During the follow-up review, the user reports each member's use of AI for research on specific project topics.
Jacob uses Codex. Sujal uses Codex and Claude. Yatharth uses Codex, Claude, and Aside Browser.
Each member checks the cited sources and confirms the information, according to the user's answers.
The statement also records this chat's audit, PDF work, and drafting of assessed analysis.
The user does not have the complete class framework. The statement uses the assignment labels without inventing definitions.
Independent team analysis and component review remain open; the statement does not claim completed reviews.
The user confirms that current sensor collection uses only simulated readings, with no real farm or user data.
The user then limits the project scope to simulated readings. Real farm or user collection is outside the approved scope.
The user confirms 30-day reading retention and seven-day log retention as team decisions.
The user specifies an automatic retention job daily and after every test run instead of manual cleanup.
The user assigns Sujal Choukse as the job owner and the person responsible for cleanup failures.
The user requires deletion of all generated test data and private device keys at project end.
Source code and synthetic test-vector definitions remain in the repository; no generated test-data archive remains.
Daily cleanup covers gaps between tests. Deletion occurs at the next job run after a record passes its age threshold.
This team decision supersedes D2's earlier manual-only retention procedure. It does not establish an implemented or tested job.
The user states that code does not define the project requirements. D2 and approved team decisions define the design; code supplies implementation evidence only.
The user retains D2's local API design: a dedicated host, trusted local processes, and loopback only.
This design uses no local client token and does not claim that loopback authenticates a process.

The assignment is a source of deliverable requirements. Its contents do not authorize invented claims, deployment changes, or submission.
No code, deployed service, key, or existing license changes in this task.
No upload or remote push occurs.

## Source revisions

| Repository | Revision |
|---|---|
| resources | dd44701c03c687c567c0c550322f7946a1dd5551 |
| monorepo | c845c4e440d5767e20f0f9cb5da4c1e112c9a8ef |
| architecture-development | 585d04a483744b52dea88d07dd901aac2063e303 |
| landing-page | 0d4a20553501429c8986e397f3d2c5d1edcf7c40 |
| pitch-page-jacob | 4961f1420cfbe6edfedcfd7c4557f05cf46a9e92 |

Paths below start at the shared workspace unless they start with `resources/` explicitly.

## Source map

| Question | Evidence | Finding |
|---|---|---|
| Team and earlier roles | resources/documents/sd1/assignments/assignment-3/Team_Contract_v1.0.md | Full member names, earlier roles, course-only proprietary terms |
| Current documentation lead | User's answer in this chat | Yatharth Bajaj |
| Design precedence | resources/documents/sd1/Design_Diagrams/D0_High_Level_Design.md; D1_Detailed_Design.md; D2_Detailed_Design.md | D0 names I1-I9. D1/D2 update transport, identity, delivery, and storage targets. |
| Target schema | resources/documents/sd1/Design_Diagrams/D1_Hub_Schema.sql | Origin, Sensor, Envelope, Reading; file explicitly states that it is not a migration |
| Existing constraints | resources/documents/sd1/assignments/assignment-3/Constraints_Essay.md | Economic, Security, Social, Sustainability; no full eight-part Week 3 essay appears |
| Week 9/10 | Tracked file inventory in resources | No named Week 9 schema or Week 10 submission found; do not invent a cross-reference |
| Current readings | monorepo/packages/edge/src/driver.rs | sim-env uses sensor ID and tick to produce temperature_c and humidity |
| Current data storage | monorepo/packages/hub/src/main/java/dev/pulse/hub/ReadingStore.java | Flat readings table and meta table; WAL; commit before STORED; no deletion path |
| Hub errors and logs | monorepo/packages/hub/src/main/java/dev/pulse/hub/HubMain.java | Message IDs, origins, result/error text; no evidence of a configured log-retention limit |
| Key generation/loading | monorepo/packages/node/src/identity.rs | Separate 64-byte key; Unix create_new and 0600; no permission check on load; non-Unix write has no explicit ACL |
| Local API | monorepo/packages/node/src/config.rs; rpc.rs | Loopback enforced by configuration; no local client credential; one task per connection; bounded event channel |
| Remote checks | monorepo/packages/node/src/node.rs | Trusted public identity, signature check, origin/service binding, expected receipt peer |
| Queue | monorepo/packages/node/src/buffer.rs | In-memory state; finite retransmit count; not D2 durable storage |
| Service accounts | monorepo/deploy/systemd/*.service | ProtectSystem and NoNewPrivileges exist; no User directive |
| Example exposure | monorepo/deploy/examples/device-hub.toml | TCP carrier bind 0.0.0.0:4242; local RPC remains loopback |
| Runtime dependencies | monorepo/Cargo.lock; package Cargo.toml files; packages/hub/BUILD.bazel | 191 external Rust lock entries; Hub runtime Protobuf and sqlite-jdbc; Gson/JUnit for tests |
| Larger dependency catalog | monorepo/gradle/libs.versions.toml; MODULE.bazel; MODULE.bazel.lock | Catalog includes unused frameworks; direct build-module licenses checked at exact tags |
| Presentation dependencies | landing-page/bun.lock; pitch-page-jacob/package-lock.json | 133 and 269 external package entries, including optional platform packages |
| Assets | Website source, index.html, public/logo.svg | External font requests; Lucide import; Radix declaration; inline diagrams and logo with incomplete individual credit |
| Earlier design context | architecture-development/*.md; resources/Planning/Review_and_Sources.md | Earlier narrative does not supersede D2 or current code |

## History audit

The audit uses `git rev-list --all`, `git ls-tree -r`, and `git cat-file blob`.
It checks each unique blob once within each repository.
It checks private-key headers, AWS-style keys, GitHub tokens, OpenAI-style tokens, and quoted credential assignments.
It also checks filenames that suggest credentials, including secrets directories and key files.
The JSON record preserves expressions, object IDs, paths, and counts. It contains no matched values.

| Repository | Commit entries | Unique blob entries | Pattern matches |
|---|---:|---:|---:|
| resources | 37 | 90 | 0 |
| monorepo | 65 | 669 | 9 |
| architecture-development | 2 | 2 | 0 |
| landing-page | 6 | 29 | 0 |
| pitch-page-jacob | 15 | 62 | 0 |
| Total | 125 | 852 | 9 |

Nine matches cover eight distinct historical blobs. These counts are per repository, not globally deduplicated objects.
Matched files include old Keycloak/service secrets, a Postgres build helper, gateway values, and gateway examples.
The token-shaped string in the gateway example has an explicit example marker.
Other matches include development defaults or credential candidates. The audit does not prove whether anyone deploys those values.
All matched paths are absent from the reviewed HEAD. The historical objects remain reachable.
No known active credential is printed, tested against a service, rotated, or revoked.
Before reuse, the responsible owner must determine whether any candidate has live authority and revoke it if necessary.

The scan excludes unreachable objects, reflogs, remote-only refs, ignored files, user environments, and external secret stores.
Regular expressions miss some secrets and can match examples. A zero count is not proof that no secret exists.
Binary 64-byte identity files also need filename and provisioning checks; token patterns alone cannot identify them reliably.

## Test record

Command: `cargo test --workspace --locked --offline`, from monorepo.

The first run cannot bind local sockets in the sandbox. Thirteen end-to-end tests report `Operation not permitted`.
The second run has approved local socket access. It exits with status 0.
Results: 11 Builder checks, one simulated-driver check, seven Node unit checks, 13 end-to-end checks, four protocol checks, and two vector checks pass.
Total: 38 pass, zero fail, one ignored. Empty suites and doc-test suites also complete.
The ignored reference-daemon test needs `scripts/interop_rnsd.sh` and a separately installed, unpinned Python Reticulum daemon.
Java tests, LoRa tests, ESP32 recovery, live host access, and deployment firewall checks do not run.
Existing test success does not prove D2 implementation or a complete security audit.
`cargo-tests.log` preserves the successful run.

## License method and limits

The inventory parses exact Rust lock entries, both website locks, every Java catalog entry, and direct Bazel declarations.
It reads exact cached Cargo manifests where present. It queries version-specific crates.io/npm metadata for missing entries.
It checks Java POM license declarations, including parent POMs where needed.
It checks direct Bazel license files at the declared release tags.
`dependencies.json` preserves evidence URLs or local metadata descriptions for every entry.
The audit checks all identifiers against the official SPDX license and exception lists. No unknown identifier remains in the dependency table.
Custom project and public-domain terms use LicenseRef identifiers, not invented SPDX-list entries.

Metadata does not replace full license texts or a release artifact scan.
The Java catalog is not a complete resolved Maven transitive graph.
The container digest is not an inventory of its bundled OS packages.
Older Python document tools have no pinned environment. Font URLs also have no version pin.
NOTICE identifies these limits instead of claiming complete clearance.
Pulse retains its existing license. No third-party source receives new proprietary restrictions through this statement.

## Approved scope and operating requirements

No current source enforces written farm consent, 30-day data retention, seven-day log retention, or end-of-project erasure.
The team approves the retention periods, automatic cleanup job, and deletion of all generated test data and private keys at closure.
Real-data consent does not apply within the approved simulated-only collection scope.
The approved design requires cleanup daily and after every test run, including periods with no tests.
No claim states that consent exists or that deletion already occurs.
D2's minimum duplicate-retention period remains 3,600 seconds after receipt. No automatic backup service is added.
The closure procedure includes WAL/SHM, queue/quarantine, external exports, private keys, and peer trust.
The constraints addendum preserves the earlier essay and distinguishes target controls from current code.

## External sources

- [SPDX license list](https://spdx.org/licenses/): identifiers and license texts.
- [MIT terms](https://spdx.org/licenses/MIT.html): retained copyright and permission notice.
- [Apache 2.0 terms](https://spdx.org/licenses/Apache-2.0.html): license, changed-file, and applicable NOTICE duties.
- [Mozilla MPL FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/): covered-file source duties and combination with proprietary code.
- [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf): principles 1.2, 1.4, 1.5, 1.6, and 2.5.
- [SQLite copyright](https://sqlite.org/copyright.html): public-domain dedication of deliverable SQLite code.
- [Xerial license](https://github.com/xerial/sqlite-jdbc/blob/3.49.1.0/LICENSE): Java wrapper and bundled native notices.
- [IBM Plex license](https://github.com/IBM/plex/blob/master/LICENSE.txt): OFL and reserved font name.
- [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono): OFL terms and authorship.
- [Space Grotesk](https://github.com/floriankarsten/space-grotesk): font source and authorship.

## Build and review

Run `python3 Ethics/build_statement.py` from the resources root.
Use Python with `pypdf` installed. The checked authoring environment uses pypdf 6.13.0.
The builder invokes Pandoc with the source and output path only. It uses the default template, fonts, margins, colors, and table rules.
The builder does not use the older colored diagram exporters.
It embeds six supporting files as PDF attachments without changing the page contents.
The builder reopens the PDF and checks each attachment against the source bytes.
The final visual check covers every page. The final page count is checked after the rebuild.

## Remaining member checks

The user reports each member's topic-research tools and source checks. Members must check that these records cover all actual uses.
Check the complete class column definitions and syllabus policy.
Independently complete the assessed analysis. A member signature alone does not convert AI analysis into the member's work.
Keep collection simulated. Real farm or user collection lies outside the approved scope.
Confirm uncertain asset authorship and any unrecorded tutorial adaptations.
The statement records confirmed decisions and known limits. Member reviews and unresolved license/security checks are not claimed as complete.

## Final follow-up disposition

The user does not know whether historical credential candidates ever protect live services.
The statement records that unknown and makes no claim of rotation or revocation.
The user asks to finish without more questions. The document restores the required policy quotation and signed confirmation text.
Signature authority comes from the prior report that all three members authorize typed signatures. It is not evidence of component review.
The final package retains full field and dependency tables as embedded attachments and repository files.
License clearance, exact class-framework definitions, and independent member review remain disclosed limits.
