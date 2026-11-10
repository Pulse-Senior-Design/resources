# Pulse

## Project Constraints Essay

**Team members:** Jacob Cohen, Sujal Choukse, and Yatharth Bajaj  
**Sentence count:** 11

### Economic

Economic constraints apply because the first release needs a Heltec WiFi LoRa 32 V4.3 board and one test sensor.  
The team has a $200 budget, and the three members share all equipment costs.  
The team owns three ESP32-S3 boards, but only one board has LoRa, so the first prototype must reuse this hardware.

### Security

Security applies because Pulse transfers farm sensor payloads, device identifiers, and collection times across LoRa and IP links.  
Viable deployments use persistent private keys, trusted peers, signed packets, loopback-only local RPC, and hub deduplication.  
Authentication increases ESP32 processing and energy use, but the team accepts this cost to block unauthorized data and commands.

### Social

Social constraints apply because Pulse helps farmers collect water and other field data where network access is limited.  
The system must keep readings during outages because missing water data can reduce the quality of irrigation decisions.

### Sustainability (Environmental)

Environmental constraints apply because farm devices must measure water conditions where electrical power and network access are limited.  
Pulse disables forwarding on battery devices and uses stable, powered relay devices to limit field energy use.  
This choice protects battery life but reduces route resilience where a farm cannot provide powered relay devices.

### Ethics statement addendum - November 9, 2026

This addendum preserves the original 11-sentence essay above.
It links the earlier constraints to [the ethics statement](../../../../Ethics_Statement.md).
The new safeguards remain proposals until the team completes its review.

**Security clarification.** The earlier security paragraph describes deployment requirements, not proof of implemented controls.
Current code checks remote signatures and binds origins and services to trusted peers.
The approved design retains D2's dedicated host, trusted local processes, and loopback-only RPC.
It uses no local client token. Loopback blocks other hosts but does not authenticate a local process.
Queue storage remains in memory. Existing key loading does not check file permissions.
Historical credential candidates remain in Git history; deletion from the current tree does not remove them.

**Ethical and privacy concerns.** The team limits this project to simulated readings.
Real farm or user collection falls outside the approved scope. Device names and times must not identify a real farm or person.
Farm-data consent does not apply to the simulated collection. The farm setting remains the target use case in D0-D2.
The team approves 30-day reading retention and seven-day log retention.
Keep duplicate keys for at least 3,600 seconds after receipt.
The team requires an automatic retention job daily and after every test run.
Sujal Choukse owns the job and responds to cleanup failures.
It removes records that pass their age thresholds at the next job run.
This requirement replaces D2's earlier manual-only cleanup procedure.
At project end, delete all generated test data and private device keys, including external copies.
Keep source code and synthetic test-vector definitions. Record the closure check without copying deleted data or keys.
Missing readings and failure results must remain visible. Safety-critical irrigation needs separate validation.

**Legal concerns.** Pulse retains its proprietary course license.
Third-party files keep their own terms. The dependency register flags MPL, LGPL, EPL, and font obligations.
Unresolved artifact and asset checks block outside distribution; this addendum does not claim complete license clearance.

**Diversity and cultural concerns.** Instructions need plain labels, explicit units, and visible fault states.
Users with limited network access need local instructions and recovery steps.
The team must check instructions with intended users before claiming usability or language coverage.
The current records contain no such user-test evidence.
