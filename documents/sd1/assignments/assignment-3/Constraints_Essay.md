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
It restricts RPC to loopback, but it does not authenticate local clients.
Queue storage remains in memory. Existing key loading does not check file permissions.
Historical credential candidates remain in Git history; deletion from the current tree does not remove them.

**Ethical and privacy concerns.** Device names, readings, and times can reveal farm operations.
The proposed procedure requires written permission before real collection and separate permission before publication.
The proposed retention limit is 30 days, with at least 3,600 seconds after receipt for duplicate checks.
The code has no automatic deletion job. The statement specifies operator deletion and closure checks.
Missing readings and failure results must remain visible. Safety-critical irrigation needs separate validation.

**Legal concerns.** Pulse retains its proprietary course license.
Third-party files keep their own terms. The dependency register flags MPL, LGPL, EPL, and font obligations.
Unresolved artifact and asset checks block outside distribution; this addendum does not claim complete license clearance.

**Diversity and cultural concerns.** Instructions need plain labels, explicit units, and visible fault states.
Users with limited network access need local instructions and recovery steps.
The team must check instructions with intended users before claiming usability or language coverage.
The current records contain no such user-test evidence.
