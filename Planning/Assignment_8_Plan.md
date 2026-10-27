# Pulse | Assignment 8

Task List, Milestones, Timeline, and Effort Matrix

**Team:** Jacob Cohen, Sujal Choukse, Yatharth Bajaj.

**Advisor:** Jeffrey Gundler.

**Plan date:** 2026-10-27. **Assignment deadline:** 2026-10-28, 11:59 p.m., America/New_York.

Pulse is a platform-independent IoT communication system for resilient farm sensor networks. The plan covers one Hub and an ESP32-S3 field device.

D0-D2 define the module names and owners. D2 controls the implementation scope. The plan retains the $200 course budget.

The plan proposes dates, effort estimates, and risks. The team checks these values before it adopts the plan. No estimate records a member interview.

The source set has no course calendar or syllabus. Historical dates show document or repository evidence, not confirmed submission dates.

The Week 14 target is November 25, 2026. This target follows the August 24 term start. The team checks the course deadline.

The implementation plan uses UC spring class dates from January 11 through April 23, 2027. The team checks course-specific deliverables at M1.

## 1. Task List (Assignment #5)

T1. Develop the C3 Node protocol v2 and signed delivery policy. Owner: Jacob Cohen.

T2. Specify the C1 Sensor Driver bounds and the hardware inventory. Owner: Sujal Choukse.

T3. Develop the C5 Hub relational schema and duplicate checks. Owner: Yatharth Bajaj.

T4. Develop the C3 Node durable Linux spool and expiry rules. Owner: Jacob Cohen.

T5. Develop the C6 Builder workload and configuration checks. Owner: Sujal Choukse.

T6. Develop the C2 Edge held samples and sensor health reports. Owner: Yatharth Bajaj.

T7. Validate the C4 Transport Adapter TCP path and peer checks. Owner: Jacob Cohen.

T8. Develop the C6 Builder atomic output and deployment checks. Owner: Sujal Choukse.

T9. Develop the C5 Hub rejection and storage health reports. Owner: Yatharth Bajaj.

T10. Develop the C3 Node ESP32 queue interface and firmware build. Owner: Jacob Cohen.

T11. Develop the C1 Sensor Driver hardware sampling and fault tests. Owner: Sujal Choukse.

T12. Develop the C5 Hub sensor decoder and trusted device setup. Owner: Yatharth Bajaj.

T13. Develop the C3 Node LittleFS recovery and RTC checks. Owner: Jacob Cohen.

T14. Develop the C6 Builder board and radio profile checks. Owner: Sujal Choukse.

T15. Develop the C2 Edge embedded scheduling and health checks. Owner: Yatharth Bajaj.

T16. Develop the C4 Transport Adapter LoRa scheduler and airtime gate. Owner: Jacob Cohen.

T17. Test the C4 Transport Adapter packet bounds and radio capacity. Owner: Sujal Choukse.

T18. Test the C2 Edge and C5 Hub delivery faults on the board. Owner: Yatharth Bajaj.

T19. Validate the C3 Node backlog recovery and board resource limits. Owner: Jacob Cohen.

T20. Validate the C1 Sensor Driver and C6 Builder acceptance evidence. Owner: Sujal Choukse.

T21. Document the C2 Edge and C5 Hub release and final demonstration. Owner: Yatharth Bajaj.

## 2. Milestones List (Assignment #6)

Complete means that a source artifact exists. It does not claim a Canvas submission or instructor acceptance. Proposed course dates require a calendar check. Internal gates occur every one to three active weeks. The winter pause has no implementation work.

| ID | Date | Outcome and status | Demonstration and check | Verifier | Dependencies |
| --- | --- | --- | --- | --- | --- |
| A1 | 2026-09-07 | Assignment 1: team biographies - Complete; repository evidence | The three biographies identify the team. Check the files and the September 7 repository history. The official due date remains unconfirmed. | Yatharth Bajaj | - |
| A2 | 2026-09-14 | Project description and advisor record - Complete; repository evidence | The project description names the team, topic, and advisor. Check the September 14 change and the September 11 meeting record. Assignment numbering requires the course calendar. | Yatharth Bajaj | - |
| A3 | 2026-09-16 | Assignment 3: contract and constraints - Complete; repository evidence | The signed contract and constraints define roles and the $200 cap. Check the source files and approval image. The September 11 meeting still shows an older $1,000 cap. | Jacob Cohen | - |
| A4 | 2026-09-25 | Assignment 4: user stories - Complete; repository evidence | The stories define five user needs and acceptance checks. Check the September 25 repository change and the current User_Stories files. | Sujal Choukse | - |
| A5 | 2026-09-30 | Assignment 5: D0 design - Complete; repository evidence | D0 defines C1-C6 and I1-I9. Check the September 30 source and PDF. The D0 header also names the Assignment 4 collection. | Jacob Cohen | - |
| A6 | 2026-10-06 | Assignment 6: D1 design - Complete; dated artifact | D1 defines the Node and Hub contracts and data model. Check its October 6 header and source history. | Yatharth Bajaj | - |
| A7 | 2026-10-14 | Assignment 7: D2 and peer review - Complete; dated artifact | D2 closes the six component designs and records peer responses. Check the consolidated PDF and the October 14 repository change. | Sujal Choukse | - |
| A8 | 2026-10-28 | Assignment 8: planning package - Planned; supplied deadline | The six required parts share task IDs, owners, dates, and totals. Each member submits the same full PDF by 11:59 p.m. | Yatharth Bajaj | A7, B0 |
| M1 | 2026-11-06 | Protocol and hardware readiness - Planned; internal gate | T1-T3 checks pass. The team records the course calendar, co-op dates, sensor selection, second radio endpoint, and cost ledger. | Sujal Choukse | T1, T2, T3 |
| M2 | 2026-11-20 | Durable desktop admission - Planned; internal gate | T4-T6 checks pass. A process restart preserves admitted work. An uncertain Edge admission keeps the original sample ID. | Yatharth Bajaj | T4, T5, T6 |
| W14 | 2026-11-25 | Week 14 progress report - Planned; provisional course target | The report reproduces Table 1 and Table 2. It adds actual hours, evidence links, and revised dates. The team checks the official deadline at M1. | Yatharth Bajaj | M2, B1 |
| M3 | 2026-12-05 | Fall implementation baseline - Planned; major internal gate | T7-T9 checks pass. Review the desktop delivery path, atomic configuration output, and signed permanent rejection before the exam pause. | Sujal Choukse | T7, T8, T9, B2 |
| M4 | 2027-01-22 | Board sampling baseline - Planned; internal gate | T10-T12 checks pass. The board builds, the driver reads a real sensor, and the Hub decodes an approved reading. | Yatharth Bajaj | T10, T11, T12 |
| M5 | 2027-02-05 | Board durability and configuration - Planned; internal gate | T13-T15 checks pass. Power interruption preserves accepted records. Invalid RTC state stops reliable admission. Profile checks reject unsafe configurations. | Sujal Choukse | T13, T14, T15 |
| M6 | 2027-02-26 | Radio integration readiness - Planned; major internal gate | T16-T18 checks pass. The team checks the measured radio budget and fault evidence. LoRa integration starts only after the gate passes. | Yatharth Bajaj | T16, T17, T18, B3 |
| M7 | 2027-03-12 | Integrated backlog proof - Planned; internal gate | T19 proves recovery within the remaining delivery window under the measured load. Record overload expiry separately from successful storage. | Sujal Choukse | T19 |
| M8 | 2027-04-02 | Acceptance evidence complete - Planned; internal gate | T20 produces a repeatable evidence set for all five stories and six published acceptance checks. Jacob reviews failures and evidence. | Jacob Cohen | T20 |
| M9 | 2027-04-23 | Final demonstration and handoff - Planned; major internal target | T21 and B4 produce a tagged release, full demonstration, report, and operator guide. The advisor checks the result. The course deadline requires confirmation. | Jeffrey Gundler; Sujal Choukse | T21, B4 |

## 3. Table 1: Timeline (Assignment #6)

Dates use YYYY-MM-DD and America/New_York. Each task spans one or two calendar weeks. Dependencies use finish-to-start order.

Table 1 separates the base finish, reserve window, and final completion. Every task reserves 20% of its expected effort. Table 2 includes that reserve.

The final calendar window holds the reserve hours. Its length follows member availability. A two-day window does not mean two full workdays.

The task windows exclude holidays from planned work. Protected blocks add schedule margin before each major gate. They do not replace task reserves.

T7-T9 use one-week windows and smaller estimates before fall exams. No task requires work during exams, the winter pause, or spring break.

R1-R4 control the board and radio gates. R5 controls the hardware decision at M1. R6 controls availability. R7 controls course dates and reports.

The asterisk marks the conservative release chain. The chain uses the fixed term dates and holiday pauses. It is not an automated slack calculation.

| Task | Statement | Owner | Start | Base finish | 20% reserve window | Completion | Dependencies | Base + reserve |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 * | Develop the C3 Node protocol v2 and signed delivery policy. | Jacob Cohen | 2026-10-29 | 2026-11-05 | 2026-11-06 to 2026-11-06 | 2026-11-06 | A8 | 25 + 5 h |
| T2 | Specify the C1 Sensor Driver bounds and the hardware inventory. | Sujal Choukse | 2026-10-29 | 2026-11-05 | 2026-11-06 to 2026-11-06 | 2026-11-06 | A8 | 25 + 5 h |
| T3 | Develop the C5 Hub relational schema and duplicate checks. | Yatharth Bajaj | 2026-10-29 | 2026-11-05 | 2026-11-06 to 2026-11-06 | 2026-11-06 | A8 | 25 + 5 h |
| T4 * | Develop the C3 Node durable Linux spool and expiry rules. | Jacob Cohen | 2026-11-09 | 2026-11-18 | 2026-11-19 to 2026-11-20 | 2026-11-20 | T1 | 25 + 5 h |
| T5 | Develop the C6 Builder workload and configuration checks. | Sujal Choukse | 2026-11-09 | 2026-11-18 | 2026-11-19 to 2026-11-20 | 2026-11-20 | T1, T2 | 25 + 5 h |
| T6 | Develop the C2 Edge held samples and sensor health reports. | Yatharth Bajaj | 2026-11-09 | 2026-11-18 | 2026-11-19 to 2026-11-20 | 2026-11-20 | T1, T2 | 25 + 5 h |
| T7 * | Validate the C4 Transport Adapter TCP path and peer checks. | Jacob Cohen | 2026-11-30 | 2026-12-03 | 2026-12-04 to 2026-12-04 | 2026-12-04 | T4 | 15 + 3 h |
| T8 | Develop the C6 Builder atomic output and deployment checks. | Sujal Choukse | 2026-11-30 | 2026-12-03 | 2026-12-04 to 2026-12-04 | 2026-12-04 | T5 | 15 + 3 h |
| T9 | Develop the C5 Hub rejection and storage health reports. | Yatharth Bajaj | 2026-11-30 | 2026-12-03 | 2026-12-04 to 2026-12-04 | 2026-12-04 | T1, T3, T6 | 15 + 3 h |
| T10 * | Develop the C3 Node ESP32 queue interface and firmware build. | Jacob Cohen | 2027-01-11 | 2027-01-20 | 2027-01-21 to 2027-01-22 | 2027-01-22 | T7, T8, T9, M3 | 25 + 5 h |
| T11 | Develop the C1 Sensor Driver hardware sampling and fault tests. | Sujal Choukse | 2027-01-11 | 2027-01-20 | 2027-01-21 to 2027-01-22 | 2027-01-22 | T2, T8 | 25 + 5 h |
| T12 | Develop the C5 Hub sensor decoder and trusted device setup. | Yatharth Bajaj | 2027-01-11 | 2027-01-20 | 2027-01-21 to 2027-01-22 | 2027-01-22 | T3, T9 | 25 + 5 h |
| T13 * | Develop the C3 Node LittleFS recovery and RTC checks. | Jacob Cohen | 2027-01-25 | 2027-02-02 | 2027-02-03 to 2027-02-05 | 2027-02-05 | T10 | 25 + 5 h |
| T14 | Develop the C6 Builder board and radio profile checks. | Sujal Choukse | 2027-01-25 | 2027-02-02 | 2027-02-03 to 2027-02-05 | 2027-02-05 | T10, T11, T8 | 25 + 5 h |
| T15 | Develop the C2 Edge embedded scheduling and health checks. | Yatharth Bajaj | 2027-01-25 | 2027-02-02 | 2027-02-03 to 2027-02-05 | 2027-02-05 | T6, T10, T11 | 25 + 5 h |
| T16 * | Develop the C4 Transport Adapter LoRa scheduler and airtime gate. | Jacob Cohen | 2027-02-08 | 2027-02-16 | 2027-02-17 to 2027-02-19 | 2027-02-19 | T13, T14 | 25 + 5 h |
| T17 | Test the C4 Transport Adapter packet bounds and radio capacity. | Sujal Choukse | 2027-02-08 | 2027-02-16 | 2027-02-17 to 2027-02-19 | 2027-02-19 | T13, T14 | 25 + 5 h |
| T18 | Test the C2 Edge and C5 Hub delivery faults on the board. | Yatharth Bajaj | 2027-02-08 | 2027-02-16 | 2027-02-17 to 2027-02-19 | 2027-02-19 | T12, T13, T15 | 25 + 5 h |
| T19 * | Validate the C3 Node backlog recovery and board resource limits. | Jacob Cohen | 2027-03-01 | 2027-03-10 | 2027-03-11 to 2027-03-12 | 2027-03-12 | T16, T17, T18, M6 | 25 + 5 h |
| T20 * | Validate the C1 Sensor Driver and C6 Builder acceptance evidence. | Sujal Choukse | 2027-03-22 | 2027-03-31 | 2027-04-01 to 2027-04-02 | 2027-04-02 | T19, T11, T14 | 25 + 5 h |
| T21 * | Document the C2 Edge and C5 Hub release and final demonstration. | Yatharth Bajaj | 2027-04-05 | 2027-04-14 | 2027-04-15 to 2027-04-16 | 2027-04-16 | T20 | 25 + 5 h |

### Milestone rows

| ID | Milestone | Completion | Dependencies |
| --- | --- | --- | --- |
| A1 | Assignment 1: team biographies | 2026-09-07 | - |
| A2 | Project description and advisor record | 2026-09-14 | - |
| A3 | Assignment 3: contract and constraints | 2026-09-16 | - |
| A4 | Assignment 4: user stories | 2026-09-25 | - |
| A5 | Assignment 5: D0 design | 2026-09-30 | - |
| A6 | Assignment 6: D1 design | 2026-10-06 | - |
| A7 | Assignment 7: D2 and peer review | 2026-10-14 | - |
| A8 | Assignment 8: planning package | 2026-10-28 | A7, B0 |
| M1 | Protocol and hardware readiness | 2026-11-06 | T1, T2, T3 |
| M2 | Durable desktop admission | 2026-11-20 | T4, T5, T6 |
| W14 | Week 14 progress report | 2026-11-25 | M2, B1 |
| M3 | Fall implementation baseline | 2026-12-05 | T7, T8, T9, B2 |
| M4 | Board sampling baseline | 2027-01-22 | T10, T11, T12 |
| M5 | Board durability and configuration | 2027-02-05 | T13, T14, T15 |
| M6 | Radio integration readiness | 2027-02-26 | T16, T17, T18, B3 |
| M7 | Integrated backlog proof | 2027-03-12 | T19 |
| M8 | Acceptance evidence complete | 2027-04-02 | T20 |
| M9 | Final demonstration and handoff | 2027-04-23 | T21, B4 |

### Protected blocks and calendar limits

| ID | Start | End | Type | Purpose and linked risk |
| --- | --- | --- | --- | --- |
| B0 | 2026-10-27 | 2026-10-28 | protected | Check all six parts before A8. Keep the PDF upload margin. R7. |
| B1 | 2026-11-23 | 2026-11-24 | protected | Check the Week 14 tables and repair evidence before W14. No new feature work. R7. |
| H1 | 2026-11-11 | 2026-11-11 | no work | Veterans Day. The task windows retain the holiday. R6. |
| H2 | 2026-11-26 | 2026-11-29 | no work | Thanksgiving break. R6. |
| B2 | 2026-12-05 | 2026-12-05 | protected | Hold review and repairs on December 5 before the M3 check at 5 p.m. Use the task reserve first. R7. |
| H3 | 2026-12-06 | 2026-12-12 | no work | Fall exams. No implementation work. R6. |
| H4 | 2026-12-13 | 2027-01-10 | no work | Protected winter pause. No implementation work. R6. |
| H5 | 2027-01-18 | 2027-01-18 | no work | Martin Luther King Jr. holiday. R6. |
| B3 | 2027-02-22 | 2027-02-25 | protected | Repair firmware and radio integration blockers before M6. Keep the LoRa gate closed if evidence fails. R1-R4. |
| H6 | 2027-03-15 | 2027-03-21 | no work | Spring break. R6. |
| B4 | 2027-04-19 | 2027-04-22 | protected | Repair acceptance failures and rehearse before M9. No new feature work. R4, R7. |
| H7 | 2027-04-24 | 2027-04-29 | no work | Spring exams. Keep the final handoff before exams. R6. |

### Critical path

A8 -> T1 -> T4 -> T7 -> M3 -> winter pause -> T10 -> T13 -> T16 -> M6 -> T19 -> T20 -> T21 -> B4 -> M9. T8 and T9 also gate T10. T14 gates T16. T17 and T18 gate T19. These parallel branches have no spare wave before their next gate. A missed branch consumes the linked protected block or moves the next gate. Recalculate the dates after each gate. Never remove a required safety or durability check to keep a date.

## 4. Table 2: Effort Matrix (Assignment #6)

All cells give total member hours. P marks the single primary owner. The owner has the largest share in every row.

Expected hours = (O + 4M + P) / 6. The reserve equals 20% of expected hours. O, M, and P below name estimate inputs.

Eighteen tasks use 25 expected hours plus 5 reserve hours. T7-T9 use 15 expected hours plus 3 reserve hours.

The task total is 495 expected hours plus 99 reserve hours, or 594 planned hours. Each member has 198 task hours.

Task hours include coding, tests, review, and task records. Protected blocks add separate availability. Each member holds two hours per weekday in B0-B4.

The protected blocks contain 12 weekdays and one Saturday. Each member holds 26 extra hours, including two hours on December 5. Total capacity is 672 team hours.

| Task | Statement | Jacob Cohen | Sujal Choukse | Yatharth Bajaj | Total hours |
| --- | --- | --- | --- | --- | --- |
| T1 | Develop the C3 Node protocol v2 and signed delivery policy. | 20 P | 5 | 5 | 30 |
| T2 | Specify the C1 Sensor Driver bounds and the hardware inventory. | 5 | 20 P | 5 | 30 |
| T3 | Develop the C5 Hub relational schema and duplicate checks. | 5 | 5 | 20 P | 30 |
| T4 | Develop the C3 Node durable Linux spool and expiry rules. | 20 P | 5 | 5 | 30 |
| T5 | Develop the C6 Builder workload and configuration checks. | 5 | 20 P | 5 | 30 |
| T6 | Develop the C2 Edge held samples and sensor health reports. | 5 | 5 | 20 P | 30 |
| T7 | Validate the C4 Transport Adapter TCP path and peer checks. | 12 P | 3 | 3 | 18 |
| T8 | Develop the C6 Builder atomic output and deployment checks. | 3 | 12 P | 3 | 18 |
| T9 | Develop the C5 Hub rejection and storage health reports. | 3 | 3 | 12 P | 18 |
| T10 | Develop the C3 Node ESP32 queue interface and firmware build. | 20 P | 5 | 5 | 30 |
| T11 | Develop the C1 Sensor Driver hardware sampling and fault tests. | 5 | 20 P | 5 | 30 |
| T12 | Develop the C5 Hub sensor decoder and trusted device setup. | 5 | 5 | 20 P | 30 |
| T13 | Develop the C3 Node LittleFS recovery and RTC checks. | 20 P | 5 | 5 | 30 |
| T14 | Develop the C6 Builder board and radio profile checks. | 5 | 20 P | 5 | 30 |
| T15 | Develop the C2 Edge embedded scheduling and health checks. | 5 | 5 | 20 P | 30 |
| T16 | Develop the C4 Transport Adapter LoRa scheduler and airtime gate. | 20 P | 5 | 5 | 30 |
| T17 | Test the C4 Transport Adapter packet bounds and radio capacity. | 5 | 20 P | 5 | 30 |
| T18 | Test the C2 Edge and C5 Hub delivery faults on the board. | 5 | 5 | 20 P | 30 |
| T19 | Validate the C3 Node backlog recovery and board resource limits. | 20 P | 5 | 5 | 30 |
| T20 | Validate the C1 Sensor Driver and C6 Builder acceptance evidence. | 5 | 20 P | 5 | 30 |
| T21 | Document the C2 Edge and C5 Hub release and final demonstration. | 5 | 5 | 20 P | 30 |
| TOTAL | All task hours, including the task reserve | 198 | 198 | 198 | 594 |

### Estimate inputs

O = optimistic; M = most likely; P = pessimistic. Each value gives total team hours.

| Task | O | M | P | Expected hours | 20% reserve | Planned hours |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | 15 | 25 | 35 | 25 | 5 | 30 |
| T2 | 15 | 25 | 35 | 25 | 5 | 30 |
| T3 | 15 | 25 | 35 | 25 | 5 | 30 |
| T4 | 15 | 25 | 35 | 25 | 5 | 30 |
| T5 | 15 | 25 | 35 | 25 | 5 | 30 |
| T6 | 15 | 25 | 35 | 25 | 5 | 30 |
| T7 | 9 | 15 | 21 | 15 | 3 | 18 |
| T8 | 9 | 15 | 21 | 15 | 3 | 18 |
| T9 | 9 | 15 | 21 | 15 | 3 | 18 |
| T10 | 15 | 25 | 35 | 25 | 5 | 30 |
| T11 | 15 | 25 | 35 | 25 | 5 | 30 |
| T12 | 15 | 25 | 35 | 25 | 5 | 30 |
| T13 | 15 | 25 | 35 | 25 | 5 | 30 |
| T14 | 15 | 25 | 35 | 25 | 5 | 30 |
| T15 | 15 | 25 | 35 | 25 | 5 | 30 |
| T16 | 15 | 25 | 35 | 25 | 5 | 30 |
| T17 | 15 | 25 | 35 | 25 | 5 | 30 |
| T18 | 15 | 25 | 35 | 25 | 5 | 30 |
| T19 | 15 | 25 | 35 | 25 | 5 | 30 |
| T20 | 15 | 25 | 35 | 25 | 5 | 30 |
| T21 | 15 | 25 | 35 | 25 | 5 | 30 |

### Workload control

Each member owns seven tasks. Equal totals do not imply equal risk. Jacob owns most firmware gates, so Sujal checks firmware evidence early.

Each standard wave assigns 30 task hours per member across its listed dates. T7-T9 assign 18 hours per member in one week. Confirm capacity before each wave.

At each Monday check, compare actual hours with the estimate. If one member exceeds the others by 10%, transfer a bounded test or record activity.

Keep the primary owner unchanged unless the team records a new decision. Regenerate the task list, timeline, and effort matrix after any ownership change.

Confirm co-op rotations and exam commitments at M1. If a member cannot reserve the planned hours, split support work and move the gate before work starts.

The short fall wave needs 18 hours per member. The team treats this as a workload risk. Use M1 to confirm capacity or move the fall gate.

## 5. Work breakdown structure

### P1. Define the implementation baseline

- T1. Develop the C3 Node protocol v2 and signed delivery policy. Owner: Jacob Cohen.
- T2. Specify the C1 Sensor Driver bounds and the hardware inventory. Owner: Sujal Choukse.
- T3. Develop the C5 Hub relational schema and duplicate checks. Owner: Yatharth Bajaj.

### P2. Build durable desktop delivery

- T4. Develop the C3 Node durable Linux spool and expiry rules. Owner: Jacob Cohen.
- T5. Develop the C6 Builder workload and configuration checks. Owner: Sujal Choukse.
- T6. Develop the C2 Edge held samples and sensor health reports. Owner: Yatharth Bajaj.

### P3. Close the fall baseline

- T7. Validate the C4 Transport Adapter TCP path and peer checks. Owner: Jacob Cohen.
- T8. Develop the C6 Builder atomic output and deployment checks. Owner: Sujal Choukse.
- T9. Develop the C5 Hub rejection and storage health reports. Owner: Yatharth Bajaj.

### P4. Bring up the field board

- T10. Develop the C3 Node ESP32 queue interface and firmware build. Owner: Jacob Cohen.
- T11. Develop the C1 Sensor Driver hardware sampling and fault tests. Owner: Sujal Choukse.
- T12. Develop the C5 Hub sensor decoder and trusted device setup. Owner: Yatharth Bajaj.

### P5. Protect board storage and configuration

- T13. Develop the C3 Node LittleFS recovery and RTC checks. Owner: Jacob Cohen.
- T14. Develop the C6 Builder board and radio profile checks. Owner: Sujal Choukse.
- T15. Develop the C2 Edge embedded scheduling and health checks. Owner: Yatharth Bajaj.

### P6. Check the radio and delivery path

- T16. Develop the C4 Transport Adapter LoRa scheduler and airtime gate. Owner: Jacob Cohen.
- T17. Test the C4 Transport Adapter packet bounds and radio capacity. Owner: Sujal Choukse.
- T18. Test the C2 Edge and C5 Hub delivery faults on the board. Owner: Yatharth Bajaj.

### P7. Prove and release the complete system

- T19. Validate the C3 Node backlog recovery and board resource limits. Owner: Jacob Cohen.
- T20. Validate the C1 Sensor Driver and C6 Builder acceptance evidence. Owner: Sujal Choukse.
- T21. Document the C2 Edge and C5 Hub release and final demonstration. Owner: Yatharth Bajaj.

## 6. Risk register

Likelihood: Low means unlikely; Medium means plausible; High means expected without control. Impact: High blocks a release gate or risks accepted data. Medium consumes a task reserve. Low needs a small correction. The team checks triggers each Monday and at each gate.

| ID / category | Risk | Likelihood / impact | Strategy | Mitigation | Owner | Trigger | Timeline response |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 / Technical | ESP32 storage loses an accepted record. | Medium / High | reduce | Inject power loss during admission and cleanup. Check recovery checksums and original deadlines. Disable reliable board release until the tests pass. | Jacob Cohen | Any accepted record disappears, corrupts silently, or gains a new deadline. | T13; B3 before M6; T19 before M7. A failure blocks reliable board release. |
| R2 / Technical | Radio capacity cannot drain the reference backlog. | High / High | reduce | Measure encoder overhead, airtime, and receipt load. Reject an invalid profile. Reduce the approved sample load only through a recorded requirements change. | Jacob Cohen | A complete frame exceeds 255 bytes, or the measured drain misses the oldest deadline. | T14, T16, T17; B3 before M6. T19 checks 3,600 seconds including delivery and receipt. |
| R3 / Technical | The RTC gives an invalid recovery time. | Medium / High | reduce | Use the battery-backed DS3231. Check the stop flag and stored acceptance time. Hold admission and replay when time is invalid. | Jacob Cohen | The RTC is missing, stops, or reports time before a stored acceptance. | T2 records RTC availability; T13 checks faults; B3 protects M6. |
| R4 / Technical | The integrated components disagree on delivery results. | Medium / High | reduce | Use common v2 vectors. Test duplicate content, permanent rejection, lost receipts, wrong peers, and mixed versions. Require STORED after commit. | Yatharth Bajaj | A FAILED message counts as stored, or a mixed-version peer accepts delivery. | T1, T3, T9, T18; B3 before M6 and B4 before M9. |
| R5 / External | A second radio endpoint or sensor exceeds the budget. | Medium / High | avoid | Check the inventory at M1. Reuse or borrow an approved endpoint. Obtain advisor approval before any purchase within the $200 cap. | Sujal Choukse | No compatible second endpoint is available at M1, or the full parts cost exceeds $200. | T2 and M1 decide equipment early. Keep TCP tests active. M6 cannot claim LoRa success without two endpoints. |
| R6 / Team | Co-op work, exams, or absence removes planned capacity. | Medium / High | reduce | Record member availability at M1. Keep review partners. Assign a bounded support activity when one owner loses time. | Yatharth Bajaj | A member loses one week, or cannot reserve the next task wave. | H1-H7 block holiday and exam work. T7-T9 use smaller estimates. Replan the next gate at the Monday check. |
| R7 / External | A missing course date causes a late or incomplete submission. | Medium / High | reduce | Check the syllabus and Week 1 calendar at M1. Add every missing graded deliverable. Record dates and the PDF check before each upload. | Yatharth Bajaj | A course item or official date differs from this plan. | A8 uses the supplied October 28 deadline. B1 protects W14. B2 and B4 protect major reports and handoff. |
| R8 / Technical | Hub disk failure prevents storage. | Medium / High | reduce | Test rollback, low-space thresholds, and operator cleanup. Keep duplicate keys for at least 3,600 seconds. Never send STORED after a failed write. | Yatharth Bajaj | Free space falls below 10%, reaches 5%, or any commit fails. | T9, T18, T20; B4 protects M9. Keep field records until a valid result or expiry. |
| R9 / Team | The plan understates firmware effort. | Medium / High | reduce | Compare actual hours each week. Review firmware evidence with Sujal. Move support work if the member totals differ by more than 10%. | Sujal Choukse | A task consumes its base hours before its base finish, or a critical task misses completion. | Use the task reserve first. B3 and B4 hold repairs. Move the next gate if the reserve cannot cover the work. |
| R10 / External | A dependency or board interface blocks the chosen carrier. | Medium / High | reduce | Keep the exact SDK pin and reference-daemon test. Check direct SX1262 support early. Assess the recorded serial RNode option within budget. | Jacob Cohen | The pinned carrier cannot build for the board, or reference packets fail to cross the carrier. | T7 establishes interoperability. M1 checks the endpoint. T10 and T16 expose board limits before B3 and M6. |
