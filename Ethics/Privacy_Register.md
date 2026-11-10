# Field-level privacy register

This table supports section 1 of `Ethics_Statement.md`. Each scalar item has a row.
Container messages, repeated arrays, and copied columns carry their listed child fields; they do not add new scalar data.
D0 uses older transport names. D1-D2 replace UDP, the identity format, and retry policy.
D2 entries describe target behavior. The current code remains protocol v1 with an in-memory queue and flat readings table.

## Shared rules

The team limits the project to simulated sensor readings, with no real farm or user data.
This statement covers sensor collection. Presentation-site requests remain a separate boundary below.
S: the simulated prototype requires no farm-data consent. The team creates its device names, readings, and configuration.
Device names and timestamps must not identify a real farm or person. Real collection falls outside the approved scope.
A: required processes, the owner, and an authorized technician on a dedicated host.
The team retains D2's trusted-process model and loopback-only RPC. Do not admit untrusted users or workloads.
There is no separate local client token. Loopback does not authenticate a local process.
Q: the D2 design requires durable files until confirmed storage, permanent rejection, or expiry. The earlier implementation audit records RAM-only behavior separately.
H: local SQLite, including WAL/SHM. The team approves a 30-day retention limit, with at least 3,600 seconds after receipt for duplicate checks.
L: host journal/captures. The team approves a seven-day retention limit, with no payload or private-key logging.
The team requires an automatic retention job for readings and logs daily and after every test run.
Sujal Choukse owns the job and responds to cleanup failures.
Daily cleanup covers gaps between tests. The periods are cleanup thresholds; deletion occurs at the next job run.
Use Hub receipt time for the reading age. Delete expired reading records transactionally.
This requirement supersedes D2's earlier manual-only retention procedure. The implementation audit remains a separate snapshot.
C: keep configuration until decommission. Remove files and revoke peer trust at project end. Git history can retain any committed copy.

At project end, first stop all components. The team requires deletion of all generated test data and private device keys.
Delete the database, WAL/SHM, queue, quarantine, configuration, logs, copied exports, and private identity files.
Check all test hosts and external copies. Record completion without copying deleted data or keys.
Keep source code and synthetic test-vector definitions in the repository. Do not keep a generated test-data archive.
Use transaction-safe row removal for ordinary retention. Close/checkpoint SQLite before deleting its full file set at shutdown.
Deletion removes files but does not prove flash erasure. Use encrypted media and destroy the volume key when disposal needs stronger assurance.
The inspected source does not establish encryption at rest or an automatic deletion job. This evidence does not define the release requirements.

## Data table

| Data item | Source / arrow | Purpose | Consent | Storage | Access | Retention |
|---|---|---|---|---|---|---|
| SensorSample.sensor_id | I1/I2 driver; I3/I5/I6/I7 | Identify the sensor. | S | Q and H; raw signal is volatile | A | Q/H |
| SensorSample.encoding | I1/I2 driver; I3/I5/I6/I7 | Select its decoder. | S | Q and H; raw signal is volatile | A | Q/H |
| SensorSample.payload | I1/I2 driver; I3/I5/I6/I7 | Store a sensor reading. | S | Q and H; raw signal is volatile | A | Q/H |
| PulseEnvelope.envelope_version | I3 Edge; I3/I5/I6/I7 | Check the schema. | S | Q and H; raw signal is volatile | A | Q/H |
| PulseEnvelope.message_id | I3 Edge; I3/I5/I6/I7 | Detect a retry. | S | Q and H; raw signal is volatile | A | Q/H |
| PulseEnvelope.origin_id | I3 Edge; I3/I5/I6/I7 | Bind a reading to its device. | S | Q and H; raw signal is volatile | A | Q/H |
| PulseEnvelope.collected_at_ms | I3 Edge; I3/I5/I6/I7 | Record sample time. | S | Q and H; raw signal is volatile | A | Q/H |
| PublishRequest.destination | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| PublishRequest.ack | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| PublishRequest.want_acceptance | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| SubscribeRequest.service | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| AckRequest.message_id | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| AckRequest.status | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| AckRequest.detail | Node/Hub; I3/I5/I6 | Explain a status or error. Exclude secrets and payloads. | S | RAM and logs | A | Session and L |
| HealthStatus.inventory_id | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.boot_id | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.uptime_seconds | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.component | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.queue_depth | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.dropped | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| HealthStatus.last_contact_ms | Node; I3/I6 HEALTH | Show device state and loss. | S | RAM; operator may copy to logs | A | Session; L if copied |
| ErrorDetail.code | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| ErrorDetail.message | Node/Hub; I3/I5/I6 | Explain a status or error. Exclude secrets and payloads. | S | RAM and logs | A | Session and L |
| Response.ok | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| DeliveryEvent.destination | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| DeliveryEvent.authenticated_sender | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusEvent.message_id | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusEvent.status | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusEvent.detail | Node/Hub; I3/I5/I6 | Explain a status or error. Exclude secrets and payloads. | S | RAM and logs | A | Session and L |
| RpcEnvelope.protocol_version | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| RpcEnvelope.request_id | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| RpcEnvelope.op | Local client/Node; I3/I6 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusUpdate.message_id | Local client/Node; I3/I6; I5 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusUpdate.status | Local client/Node; I3/I6; I5 | Route a request, report a result, or bind a verified sender. | S | RAM; referenced data follow Q/H | A | Session; Q/H for referenced data |
| StatusUpdate.detail | Node/Hub; I3/I5/I6 | Explain a status or error. Exclude secrets and payloads. | S | RAM and logs | A | Session and L |
| SignedPayload.ack | I4/I5 Node | Check the sender and carry data or a receipt. | S | Packet buffer; signed data in Q | A | Q; receipt ends after processing |
| SignedPayload.data | I4/I5 Node | Check the sender and carry data or a receipt. | S | Packet buffer; signed data in Q | A | Q; receipt ends after processing |
| TransportPacket.payload | I4/I5 Node | Check the sender and carry data or a receipt. | S | Packet buffer; signed data in Q | A | Q; receipt ends after processing |
| TransportPacket.sender_identity | I4/I5 Node | Check the sender and carry data or a receipt. | S | Packet buffer; signed data in Q | A | Q; receipt ends after processing |
| TransportPacket.signature | I4/I5 Node | Check the sender and carry data or a receipt. | S | Packet buffer; signed data in Q | A | Q; receipt ends after processing |
| readings.received_at_ms | Hub SQLite; I7 | Record Hub arrival time. | S | H | A | H; configured binding follows C |
| meta.key | Hub SQLite; I7 | Identify an internal storage counter. | S | H | A | H; configured binding follows C |
| meta.value | Hub SQLite; I7 | Store an internal counter; table currently has no write path. | S | H | A | H; configured binding follows C |
| Origin.expected_sender [D1] | Hub SQLite; I7 | Bind a configured origin to its expected peer. | S | H | A | H; configured binding follows C |
| Envelope.envelope_bytes [D1] | Hub SQLite; I7 | Compare complete duplicate content. | S | H | A | H; configured binding follows C |
| Spool.version [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.destination [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.expected_peer_hash [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.ack_mode [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.accepted_at_ms [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.deadline_ms [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.signed_wrapper [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| Spool.checksum [D2] | C3; I3/I4 restart path | Recover admitted work and its original deadline. | S | Q: Linux files / ESP32 LittleFS [target] | A | Q; quarantine cleanup needs an operator |
| HEALTH extension.sensor_id [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.state [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.error_code [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.clock_state [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.free_bytes [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.total_bytes [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.severity [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| HEALTH extension.stale [D2] | C2/C5; local v2 [target] | Expose stopped sensors, invalid clocks, and low storage. | S | RAM and logs [target] | A | Session; L if logged |
| schema_version | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.id | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.key_file | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.limits.best_effort_capacity | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.limits.reliable_capacity | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.limits.expiry_seconds | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.limits.max_retransmits | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| node.limits.retransmit_interval_seconds | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.transport | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.interfaces[].type | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.interfaces[].bind | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.interfaces[].address | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.trusted[].id | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.trusted[].identity | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.trusted[].origin_ids[] | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.trusted[].provides[] | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| reticulum.trusted[].accepts[] | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| local_api.carrier | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| local_api.bind | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| local_api.connect | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.enabled | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.hub_destinations[] | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.ack | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.want_acceptance | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.sensors[].id | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.sensors[].driver | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| edge.sensors[].interval_seconds | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| hub.enabled | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| hub.service | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| hub.database | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| build.schema_version | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| build.node_target | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| build.edge_target | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| build.hub_target | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| CLI.platform | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| CLI.input_path | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| CLI.output_path | Engineer; I8/I9 | Configure identity, access, routing, storage, sampling, or build selection. | S | C: device TOML; split TOML/flags | A | C |
| private_identity.X25519_secret | Out-of-band key generation; I9 provisioning | Encrypt addressed traffic and sign Pulse packets. | S | Separate 64-byte file, Unix 0600; process RAM | Owner process and host admin | Until decommission or replacement; revoke trust first |
| private_identity.ed25519_seed | Out-of-band key generation; I9 provisioning | Encrypt addressed traffic and sign Pulse packets. | S | Separate 64-byte file, Unix 0600; process RAM | Owner process and host admin | Until decommission or replacement; revoke trust first |
| sensor.raw_signal | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| sensor.temperature_c | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| sensor.humidity | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| sensor.seed | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| sensor.tick | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| driver.bus_address [D2] | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| driver.units [D2] | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| driver.valid_range [D2] | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| driver.max_payload_bytes [D2] | I1/I2 or configured driver; sim-env today | Read, interpret, simulate, or bound sensor values. | S | RAM; temperature and humidity also enter payload in H | A | Session; H for stored values; C for settings |
| log.time | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.level | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.component | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.message_id | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.origin_id | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.error_code | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.retry_count [D2] | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.peer | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.service | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.address | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.conn_id | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.error_text | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| log.queue_loss_count [D2] | Components; journal/stderr/serial | Diagnose faults. Error text needs redaction review. | S | L: OS journal, terminal, or serial capture | Host admin / authorized technician | L |
| carrier.source_address | I4/I5 Reticulum/network | Reach the intended peer. Network observers can see traffic metadata. | S; peer provisioning is not consent from observers | Carrier memory; external network logs outside Pulse control | Peer; network observer may see metadata | Carrier/network policy unknown; no Pulse archive specified |
| carrier.destination_address | I4/I5 Reticulum/network | Reach the intended peer. Network observers can see traffic metadata. | S; peer provisioning is not consent from observers | Carrier memory; external network logs outside Pulse control | Peer; network observer may see metadata | Carrier/network policy unknown; no Pulse archive specified |
| carrier.announce_public_identity | I4/I5 Reticulum/network | Reach the intended peer. Network observers can see traffic metadata. | S; peer provisioning is not consent from observers | Carrier memory; external network logs outside Pulse control | Peer; network observer may see metadata | Carrier/network policy unknown; no Pulse archive specified |
| carrier.service_hash | I4/I5 Reticulum/network | Reach the intended peer. Network observers can see traffic metadata. | S; peer provisioning is not consent from observers | Carrier memory; external network logs outside Pulse control | Peer; network observer may see metadata | Carrier/network policy unknown; no Pulse archive specified |
| carrier.routing_metadata | I4/I5 Reticulum/network | Reach the intended peer. Network observers can see traffic metadata. | S; peer provisioning is not consent from observers | Carrier memory; external network logs outside Pulse control | Peer; network observer may see metadata | Carrier/network policy unknown; no Pulse archive specified |
| upload.farm_data | No such runtime interface in D0-D2 | No cloud upload, account profile, or file form in required release. | No collection | None | None | None |
| upload.file_attachment | No such runtime interface in D0-D2 | No cloud upload, account profile, or file form in required release. | No collection | None | None | None |
| site.client_ip | Presentation sites; browser to Google Fonts/hosting | Deliver the site and external fonts. | No explicit consent control in reviewed source | External provider logs; not Hub SQLite | Provider; live settings unverified | Provider policy; not established by local source |
| site.user_agent | Presentation sites; browser to Google Fonts/hosting | Deliver the site and external fonts. | No explicit consent control in reviewed source | External provider logs; not Hub SQLite | Provider; live settings unverified | Provider policy; not established by local source |
| site.font_request_url | Presentation sites; browser to Google Fonts/hosting | Deliver the site and external fonts. | No explicit consent control in reviewed source | External provider logs; not Hub SQLite | Provider; live settings unverified | Provider policy; not established by local source |
| site.request_time | Presentation sites; browser to Google Fonts/hosting | Deliver the site and external fonts. | No explicit consent control in reviewed source | External provider logs; not Hub SQLite | Provider; live settings unverified | Provider policy; not established by local source |
