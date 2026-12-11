# eNav-ECDIS — Specify-Stage Use-Case Spec

> **Status:** Specify stage — domain step, naval-maritime roster step (cycle 4, pointer 3→4), 2026-12-09.
> **Source datasheet:** `eTransport_CAD_Design/maritime_systems/product_datasheet.md`, v1.0 2026-06-03, blob `041e5ad4`, 850 B, read live 2026-12-09.
> **Source BOM:** `eTransport_CAD_Design/maritime_systems/bom.csv`, blob `52c11293`, 1,050 B, total $106.65, read live 2026-12-09.
> **Source power sim:** `eTransport_CAD_Design/maritime_systems/simulation/power_budget_sim.py`, blob `484530f5`, 611 B, re-computed live 2026-12-09 (41.32 W).
> **Source register:** `~/workspace/embeddedos-daily/state.json`, `domains.items.naval-maritime` (hardware use case, pipeline stage "selected", last researched 2026-12-08).
> **Source rule:** every factual claim in this spec comes from the live datasheet, the live BOM, the live power sim, the register, or growth-backlog items V1–V3 (filed 2026-10-31) and V7–V8 (filed 2026-12-08), or is labelled **PROPOSED**. Nothing else is asserted as a datasheet fact.
> Pins re-verified against a first-party read on 2026-12-09 are marked **VERIFIED**; pins carried from the datasheet, BOM, sim, or register after a live read today are marked **CARRIED**; standard numbers confirmed only by convergent secondary sources are marked **SECONDARY**; anything that could not be verified is marked **UNVERIFIED**. This spec certifies nothing, and claims no type approval.

## 1. Product summary (datasheet)

eNav-ECDIS is a bridge chart workstation — the naval-maritime reference
product. It consumes NMEA 2000 sensor data (GNSS position, heading, depth)
and AIS traffic from the eAIS-Pro peer, and displays S-57 ENCs on a
sunlight-readable bridge display, on an S-101-ready chart path. It is a
display-and-ingest unit: it never transmits AIS itself, and it never
navigates the vessel — it presents the picture the bridge navigates by.

| Parameter | Datasheet value |
|---|---|
| Model | eNav-ECDIS — electronic chart display |
| CPU | NXP i.MX 8M Plus (quad Cortex-A53) |
| Display | 27" IPS 1920×1200, sunlight readable |
| Charts | S-57/S-63 encrypted ENC charts |
| Interfaces | NMEA 2000, NMEA 0183, AIS, Ethernet |
| Power | 24VDC IEC 60945 |
| Operating temp | −15 °C to +55 °C |
| Ingress | IP56 |
| Family peers | eSonar-Pro (IEC 60945), eVMS-500 (MARPOL, SOLAS), eAIS-Pro (AIS Class A, IEC 61993-2), eAutoPilot (IMO MSC.1/Circ.1638) |

## 2. Hardware inventory

The BOM is the maritime-systems BOM: the lines that fall under a
datasheet category or interface (processor, NMEA 2000, NMEA 0183,
Ethernet) do so at family/category level — the datasheet names
categories and families, not part numbers, and its eNav-ECDIS table
(CPU, Display, Charts, Interfaces, Power, Operating temp, Ingress) has
no memory, wireless, crypto, or USB-PD row. BOM-only selections (exact
SKUs, memory, wireless, crypto, USB-PD, passives) are therefore
BOM-sourced, not independently datasheet-verified — as the Basis column
below records. BOM total **$106.65** (approximate, per the BOM
itself). The BOM covers the compute board only — no display panel, no
enclosure, no NMEA 2000 drop cable/connector, no 24 VDC input connector
(§8.9).

| Ref | Part | Role | Basis |
|---|---|---|---|
| U1 | NXP MIMX8ML8DVNLZAB, BGA, $28.00 | i.MX 8M Plus quad-core + NPU — chart rendering, NMEA/AIS ingest, display | Datasheet + BOM |
| U2 | 2× Samsung K4EBE304EB-EGCG, BGA, $14.00 ea | 8 GB LPDDR4X (×2) — chart + track memory | BOM |
| U3 | Samsung KLMAG2JENB-B041, BGA, $18.00 | 64 GB eMMC — chart store | BOM |
| U4 | 4× Microchip KSZ9031RNXIA, QFN48, $4.50 ea | GbE PHY (×4) — Ethernet | BOM |
| U5 | Microchip MCP2518FD, SOIC14, $2.80 | NMEA 2000 CAN FD controller — sensor + AIS bus | Datasheet + BOM |
| U6 | Maxim MAX3485EESA+T, SOT23-8, $0.85 | NMEA 0183 RS-422 transceiver — legacy sensor path | Datasheet + BOM |
| U7 | Espressif ESP32-S3-WROOM-1, QFN56, $3.80 | Wi-Fi + BLE ("Wi-Fi 6" CARRIED from BOM `bom.csv:8`, unconfirmed — §8.14) — shore/owner visibility leg, never a navigation input | BOM |
| U8 | Microchip ATECC608B-MAHDA-T, UDFN8, $0.95 | Crypto co-processor — S-63 key-store candidate (PROPOSED role, §5.4) | BOM |
| U9 | TI TPS65988DHRSKT, FCBGA64, $5.50 | USB-C PD controller — host/device role UNVERIFIED (§8.7) | BOM |
| C1/R1 | 30× 100 nF, 15× 10 kΩ | Decoupling / pull | BOM |

Notes:
- **No display panel appears in the BOM.** The 27" IPS panel the
  datasheet specifies is not a BOM line — yet the power sim prices it at
  35.0 W, 85% of the whole budget (§6). The panel is a procurement gap,
  not a priced part (§8.9).
- **No NMEA 2000 drop cable, bus connector, or 24 VDC input connector
  appears in the BOM.** The board has the controller (U5) but no stated
  way to join the bus or the ship's power. Both are bundle-stage items.
- **No eAIS-Pro hardware appears in this BOM.** The peer unit is a
  separate product with no BOM or datasheet in this directory (§8.6).
  This spec contracts the PGN exchange with the peer (§5.3); it does not
  specify the peer's internals.
- Memory attachment is **UNVERIFIED** — the BOM does not say which memory
  hangs off which processor, and this spec does not guess (§8.8).

## 3. Feature list the hardware needs

Source column: D = datasheet, B = BOM, R = register use case, S = this spec
(decided §5), P2 = PROPOSED (not in any source; needs a decision before it
becomes a requirement).

| # | Feature | Source | Hardware it exercises |
|---|---|---|---|
| F1 | Consume GNSS position / COG & SOG / time over NMEA 2000 | D, R, S | U1, U5 |
| F2 | Consume vessel heading over NMEA 2000 | D, R, S | U1, U5 |
| F3 | Consume water depth over NMEA 2000 | D, R, S | U1, U5 |
| F4 | Consume AIS traffic (Class A + B, AtoN, static data) from eAIS-Pro | D, R, S | U1, U5 |
| F5 | Display S-57 ENCs (S-63 encrypted) on the 27" bridge display | D, R, S | U1, U2–U3 |
| F6 | Legacy NMEA 0183 sensor path (GGA/RMC/HDT/depth/AIS sentences) | D, S | U1, U6 |
| F7 | Ethernet to the bridge network (4× GbE PHY) | D, B | U1, U4 |
| F8 | Shore/owner visibility leg over Wi-Fi (never a navigation input) | B, S | U7 |
| F9 | S-101 chart-read capability (migration, §5.4 — not v1) | R, S | U1, U3 |
| F10 | Operate on 24 VDC, −15 °C to +55 °C, IP56 | D, S | Enclosure + power path (not in BOM) |
| F11 | Safe state: never synthesize a fix, depth, or target (§5.6) | S | U1 |
| F12 | CPA/TCPA collision-avoidance computation | P2 — **NOT in this slice**; N5 decides whether it belongs here (§8.5) | (none selected) |

F12 is **PROPOSED** only and explicitly out of scope: no
collision-avoidance computation exists in any source, and the workstation
displays targets — it does not compute closest approach. It is listed so
the exclusion is a decision, not an oversight.

## 4. Protocols and interfaces

| Link | Protocol / shape | Source |
|---|---|---|
| Sensors ↔ workstation | NMEA 2000 PGNs over Classic CAN 250 kbps into U5 (§5.2) | D, R, S |
| eAIS-Pro ↔ workstation | AIS PGNs over the same NMEA 2000 bus (§5.3) | D, R, S |
| Legacy sensors ↔ workstation | NMEA 0183 sentences over RS-422 (U6): GGA, RMC, HDT, DBT/DPT, VDM/VDO | D, S (§5.2) |
| Workstation ↔ bridge network | Ethernet (U4, 4× GbE PHY) | D, B |
| Workstation ↔ shore/owner | Wi-Fi via U7 ("Wi-Fi 6" CARRIED from BOM, unconfirmed — §8.14) — visibility only, never navigation data | B, S |
| Workstation ↔ display | 27" IPS 1920×1200 panel — panel itself not in the BOM (§2) | D |
| U1 ↔ U7 | i.MX 8M Plus ↔ ESP32-S3 link — **PROPOSED**, interconnect not named in any source | P2 |
| Workstation ↔ power | 24 VDC bus (sim) — input connector **not in the BOM** | Sim, S |

Constraints carried from the register and live verification (2026-12-09):
- The NMEA 2000 / AIS ingest contracts do not exist in eos/eNet today
  (V2, still open): no CAN transport, no PGN parser, no AIS target
  model. The existing eos parser (`drivers/src/gps_nmea.c`, blob
  `1c9f63af`, 2,155 B) parses GGA only. This spec's §5.2/§5.3 are the
  contracts V2 builds against. **No PGN field layout is reproduced
  here** — the standard is copyrighted; this spec references PGN numbers
  and message names only (V2's own rule).
- The EoSim maritime simulation does not emit a feed today (V3/V6, still
  open): `eosim/engine/native/simulators/maritime.py`, blob `aed7611b`,
  4,588 B, has no NMEA emission and no AIS wire feed. The sim exercises
  §5.2/§5.3 feeds once V2 fixes the contract shape; V8 fixtures it with
  real S-101 test datasets (§5.4).
- The chart path is S-57 now (§5.4). No S-101 reader exists anywhere in
  the org; no S-101 claim is made in this spec.
- No naval hop is walkable in the hardware self-check set until V6 lands
  (a chart display cannot be debugged without a replayable feed, and the
  existing sim emits none). The chain at Verify: workstation → NMEA 2000
  sensor peers (GNSS/heading/depth) + AIS/VDES traffic → S-101 chart
  display → shore/owner visibility via the cloud chain → analytics.

## 5. N1–N4 — decisions executed in this spec

### 5.1 N1 — Platform pin — DECIDED: NXP i.MX 8M Plus display unit + eAIS-Pro peer

**The platform is the NXP i.MX 8M Plus (MIMX8ML8DVNLZAB) display unit,
with the eAIS-Pro Class A transponder as its first peer unit.**

Rationale (all figures from live sources):
- The family-level pin is the datasheet's; the exact SKU is the BOM's
  alone. The datasheet pins "NXP i.MX 8M Plus (quad Cortex-A53)";
  `MIMX8ML8DVNLZAB` at $28.00 (U1) is BOM-only, not a second independent
  confirmation. The eAIS-Pro pin is a datasheet Product Family table
  row only (AIS Class A, IEC 61993-2) — not a BOM line and not a second
  independent source: no eAIS-Pro hardware appears in this BOM (§2,
  §8.6). The pin is therefore a restatement of the datasheet family
  plus the BOM selection, not of two agreeing sources for both parts.
  The BOM's "+ NPU" on U1 is
  carried, not relied on: nothing in this spec needs the NPU.
- Role split is fixed by the datasheet and the register: the i.MX 8M Plus
  owns chart rendering, NMEA 2000 / NMEA 0183 ingest, and the display;
  eAIS-Pro owns the VHF/AIS transponder function. The workstation never
  transmits AIS — own-vessel AIS is eAIS-Pro's job, delivered to the
  workstation as PGNs (§5.3). Neither part substitutes for the other.
- Transport hardware follows the roles: the MCP2518FD (U5) is the NMEA
  2000 controller. The controller is CAN FD-capable; the network is
  Classic CAN at 250 kbps — **SECONDARY** (IEC 61162-3 bus rate, no
  first-party copy read). The FD capability is unused headroom, not a
  network claim.
- Open: the i.MX 8M Plus ↔ ESP32-S3 interconnect (§4, PROPOSED) — no bus
  or protocol is named in any source. The interconnect decision is a
  bundle-stage item; nothing else in this spec depends on it.
- The ESP32-S3 (U7) is the visibility leg only: Wi-Fi + BLE to shore /
  owner ("Wi-Fi 6" is CARRIED from the BOM, unconfirmed — §8.14).
  It is never a navigation input — a lost Wi-Fi link degrades visibility, never the chart (§5.6).

### 5.2 N2 — NMEA 2000 PGN set consumed — DECIDED: the PGNs below, receive-only

**The workstation consumes exactly the PGN set in this table (receive
direction). It transmits no NMEA 2000 PGN in this slice.**

PGN numbers and message names are **SECONDARY** (convergent manufacturer
documentation: Raymarine NMEA 2000 PGN support, first-party docs, and
Garmin/B&G manuals, all re-read 2026-12-09; no licensed NMEA 2000
standard copy was read, and no field layout is reproduced).

| PGN | Message | Consumed for | Basis |
|---|---|---|---|
| 129025 | Position, Rapid Update | Own-ship lat/lon at 10 Hz | SECONDARY |
| 129026 | COG & SOG, Rapid Update | Own-ship course/speed over ground | SECONDARY |
| 129029 | GNSS Position Data | Own-ship GNSS fix, quality, satellites | SECONDARY |
| 129033 | Time & Date | Own-ship time base | SECONDARY |
| 126992 | System Time | Supporting time base | SECONDARY |
| 127250 | Vessel Heading | True/magnetic heading | SECONDARY |
| 128267 | Water Depth | Depth below transducer | SECONDARY |
| 129283 | Cross Track Error | Route cross-track error for the chart | SECONDARY |
| 129284 | Navigation Data | Bearing/distance to waypoint, route data | SECONDARY |

Rationale and honest scope limit:
- The set is the register's "GNSS/heading/depth" use case, made concrete:
  position + COG/SOG + time (129025/129026/129029/129033/126992),
  heading (127250), depth (128267), and the two route PGNs the chart
  needs to draw the active leg (129283/129284). Nothing else is consumed.
- The legacy path mirrors it in NMEA 0183 sentences over U6: GGA (fix),
  RMC (recommended minimum), HDT (true heading), DBT/DPT (depth),
  VDM/VDO (AIS). The 0183 sentence names are the V2 inventory; the eos
  parser today handles GGA only — RMC/HDT/DBT/DPT/VDM/VDO parsing is
  V2's work, not this spec's.
- Out of the v1 set, decided here: route-import PGN 129285 (Route/WP
  Information) — direction and need undecided, N5 (§8.5). No other PGN
  is consumed; a sensor sending anything else is ignored, not an error.
- Precedence is **UNDECIDED** (N5): when the same datum arrives over
  both NMEA 2000 and NMEA 0183, which source wins is not fixed here.

### 5.3 N3 — AIS handling — DECIDED: eAIS-Pro delivers, workstation holds and ages out

**AIS traffic arrives from the eAIS-Pro peer as NMEA 2000 PGNs. The
workstation holds one target per MMSI, displays it, and ages it out on
silence. It transmits nothing.**

| PGN | Message (ITU-R M.1371) | Consumed for | Basis |
|---|---|---|---|
| 129038 | AIS Class A Position Report (msgs 1, 2, 3) | Class A target position, COG/SOG, nav status | SECONDARY |
| 129039 | AIS Class B Position Report (msg 18) | Class B target position | SECONDARY |
| 129040 | AIS Class B Extended Position Report (msg 19) | Class B target position + dimensions | SECONDARY |
| 129041 | AIS Aids to Navigation (AtoN) Report (msg 21) | AtoN position + type | SECONDARY |
| 129793 | AIS UTC and Date Report (msg 11) | AIS network time reference | SECONDARY |
| 129794 | AIS Class A Static and Voyage Related Data (msg 5) | Class A vessel name, callsign, destination, ETA | SECONDARY |
| 129809 | AIS Class B "CS" Static Data Report, Part A (msg 24A) | Class B vessel name | SECONDARY |
| 129810 | AIS Class B "CS" Static Data Report, Part B (msg 24B) | Class B dimensions, type | SECONDARY |

Rationale:
- The eight PGNs are the complete position + static set for Class A,
  Class B, and AtoN traffic — the traffic the bridge needs to see. The
  ITU-R M.1371 message numbers are the Actisense VDM/VDO conversion
  mapping (secondary, convergent with the Raymarine/Garmin lists).
- Target model (decided): one target per MMSI; position reports update
  the target's kinematics; static reports (129794/129809/129810) attach
  name/dimensions to the same MMSI; a Part A without a Part B (or the
  reverse) still displays, flagged incomplete — never held back for a
  missing half.
- Own-vessel AIS is **not** displayed from these PGNs: the workstation's
  own ship comes from its GNSS PGNs (§5.2), not from the eAIS-Pro's
  VDO. The VDO path is the peer's transmit confirmation, not a display
  input.
- Out of the v1 set, decided here: binary/safety/addressed AIS PGNs
  (129795, 129797, 129798, 129801, 129802, 129811, 129812) — not
  consumed in v1; N5 decides (§8.5). No safety-message handling is
  specified in this slice.
- Staleness is decided in the safe state (§5.6): a target is stale after
  **2× its configured reporting interval (PROPOSED threshold — N5
  confirms the interval)**. A stale target is flagged stale on the
  chart and ages out; it is never presented as current, and never
  deleted on stale data.

### 5.4 N4 — Chart path — DECIDED: S-57 now, S-101 Ed 2.1.0 migration path, S-98/S-164 in force

**Now: S-57 ENCs (S-63 encrypted). Migration: S-101, targeting Ed 2.0.0
first, then Ed 2.1.0. No S-101 claim until a reader exists. No type
approval is claimed at any point in this spec.**

Rationale:
- **Now (CARRIED, datasheet):** the chart line is "S-57/S-63 encrypted
  ENC charts". The v1 chart path displays S-57 ENCs decrypted under
  S-63. The ATECC608B crypto co-processor (U8) is the S-63 key-store
  **candidate** — PROPOSED role only; the S-63 scheme, key provisioning,
  and permit handling are not specified here (§8.7).
- **S-101 Ed 2.1.0 published 24 Nov 2026 — SECONDARY-confirmed**
  (iown.city, re-read live 2026-12-09; IHO CL 50/2026 is first-party
  only for the vote call, deadline 13 Nov 2026 — the IHO GI Registry
  first-party re-read is still pending). Ed 2.0.0 stays in force
  alongside 2.1.0 until Member States set a removal date — **VERIFIED**
  (IHO CL 50/2026, first-party text, read 2026-12-08). Publication
  alone establishes neither operational applicability nor type approval.
- **Migration order (decided):** S-101 read capability targets Ed 2.0.0
  first, then 2.1.0 — because the open-source chart-read path the
  harness prototypes against is 2.0.0: GDAL 3.14's S-101 read driver
  pins `PRODUCT_EDITION` 2.0 only — **VERIFIED** (gdal.org first-party
  docs, re-read 2026-12-09). V8's fixture is the S-101 Ed 2.0.0 test
  datasets through that driver; a 2.1.0 fixture waits on tooling.
- **S-98 Ed 3.0.0 + S-164 Ed 2.0.0 applicable 12 Nov 2026 —
  SECONDARY** (iown.city; unverified item 40 half-closed 2026-12-08).
  The type-approval test infrastructure now exists except for IEC 61174
  Ed 5: the datasets are no longer "still in development". First-party
  registry re-read still pending.
- **IEC 61174 Ed 5 — NOT PINNED, forecast conflict UNVERIFIED:**
  safety4sea (June 2026, secondary) still July 2027; shipfinex
  (reading the IEC catalogue, secondary) still Stage ACD, forecast
  31 Dec 2028. The conflict persists and no forecast is pinned here —
  the architect's flag stands. Consequence, derived not first-party: if
  Dec 2028 is right, EU MED type approval cannot reach any manufacturer
  before 2029 — after the 1 Jan 2029 mandatory-install date, i.e. a
  type-approved S-100 ECDIS may not exist when the mandate bites.
- **Mandate clock (SECONDARY, carried from 2026-11-13 research):**
  MSC.530(106)/Rev.1 — S-100 ECDIS voluntary from 1 Jan 2026,
  mandatory for new installs 1 Jan 2029. The datasheet's S-57-only line
  is the exposure V1 named: a design started late 2026 faces the
  1 Jan 2029 cliff. This spec is the S-100 readiness note V1 asked for;
  the datasheet chart-line edit itself is a follow-on PR (§8.1).
- **Out of v1 scope:** S-102 high-resolution bathymetry (Sweden plans
  S-102 in public fairways from 2026 — secondary, carried) is a watch
  item, not a v1 chart layer (§8.10).

### 5.5 Standards pin — PINNED (datasheet pins carried; revisions UNVERIFIED unless noted)

| Standard | Pin | Basis |
|---|---|---|
| IEC 61174 — ECDIS performance standard | **Pinned** (datasheet) | **CARRIED** from the datasheet. Edition **UNVERIFIED**; Ed 5 forecast conflict recorded in §5.4, no date pinned. |
| SOLAS — carriage / ECDIS carriage | **Pinned** (datasheet) | **CARRIED** from the datasheet. No chapter cited — **UNVERIFIED**. |
| IEC 60945 — maritime navigation equipment (environmental / power) | **Pinned** (datasheet) | **CARRIED** from the datasheet (24 VDC line). Edition **UNVERIFIED**. |
| IEC 61993-2 — AIS Class A transponder | **Pinned** (datasheet, eAIS-Pro) | **CARRIED** from the datasheet. Edition **UNVERIFIED**. Peer internals not specified here (§8.6). |
| IEC 61162-3 — NMEA 2000 (CAN) | **Pinned** (feed contract) | **SECONDARY** (V2 evidence, 2026-10-31 research §2). Edition **UNVERIFIED**; bus rate 250 kbps, §5.1. |
| IEC 61162-1 — NMEA 0183 (serial) | **Pinned** (legacy path) | **SECONDARY** (V2 evidence). Edition **UNVERIFIED**. |
| IHO S-57 — ENC transfer standard | **Pinned** (chart path, now) | **CARRIED** from the datasheet. Edition **UNVERIFIED**. |
| IHO S-63 — ENC data protection | **Pinned** (chart path, now) | **CARRIED** from the datasheet. Edition **UNVERIFIED**; key handling is §8.7. |
| IHO S-101 Ed 2.0.0 / Ed 2.1.0 — ENC product specification | **Pinned** (migration target) | Ed 2.1.0 published 24 Nov 2026 **SECONDARY**; Ed 2.0.0 in force **VERIFIED** (CL 50/2026). Migration order §5.4. |
| IHO S-98 Ed 3.0.0 — interoperability | **Pinned** (applicability) | **SECONDARY** (applicable 12 Nov 2026). |
| IHO S-164 Ed 2.0.0 — test datasets | **Pinned** (applicability) | **SECONDARY** (applicable 12 Nov 2026). |
| IMO MSC.530(106)/Rev.1 — S-100 ECDIS mandate timeline | **Pinned** (mandate clock) | **SECONDARY** (voluntary 1 Jan 2026, mandatory new installs 1 Jan 2029). |
| IMO MSC.1/Circ.1638 — autonomous vessel (eAutoPilot, family only) | **Not pinned for this product** | Datasheet family row only; not eNav-ECDIS scope. |
| ITU-R M.1371 — AIS message set | **Pinned** (AIS mapping) | **SECONDARY** (Actisense VDM/VDO conversion mapping). |

Caveat (honest): NMEA 2000 (IEC 61162-3) and NMEA 0183 (IEC 61162-1)
are copyrighted/licensed standards. No PGN field layout, sentence field
definition, or message catalogue is reproduced in this spec — the pins
above name the PGNs and sentences; the licensed copies gate all parser
work (V2). IHO S-101/S-98/S-164 editions are named; their contents are
not reproduced.

### 5.6 Safe state — DECIDED: fail-closed picture, never synthesize, never clear on stale data

**The safe state is decided as follows (the register's proposed state,
decided here, mirroring the eC4I-7000 safe-state shape):**
- **Never synthesize a fix.** No GNSS PGN → no own-ship symbol. The
  chart shows the last-known position flagged STALE with time-since-fix
  — never interpolated, never model-filled, never presented as current.
- **Never synthesize depth.** No depth PGN → no depth readout. A missing
  depth is a missing depth, not a modelled one.
- **Never synthesize a target.** A silent AIS source contributes nothing
  until it reports again. No interpolation, no cross-source substitution.
- **Never clear on stale data.** A target or charted hazard raised on
  fresh data stays on the chart until fresh data removes it. Stale data
  cannot delete it, and the absence of data is not evidence it is gone.
- A target is **stale** when no report has arrived within **2× its
  configured reporting interval (PROPOSED threshold — N5 confirms the
  interval)**. A stale target is flagged stale on the chart and ages out;
  it is never presented as current.
- On loss of all position sources: the display holds the last-known
  position flagged STALE — the bridge sees a held picture, never a live
  one. On loss of Wi-Fi (U7): visibility degrades; the chart does not.
- An undecryptable ENC is not displayed; the failure is shown, not
  hidden. No fallback to unlicensed data is specified.

### 5.7 Power/thermal frame — FRAME STATED, NOT CLOSED

Known quantities (from the live power sim, re-computed 2026-12-09):
- Single operating point: **41.32 W total** (i.MX 8M Plus 4.5 W, LPDDR4X
  0.6 W, eMMC 0.2 W, GbE PHY ×4 0.72 W, 27" IPS display 35.0 W, NMEA
  2000 controller 0.05 W, Wi-Fi 0.25 W); 24 V load-side current →
  **1,722 mA** (41.32 W load / 24 V). That figure is load-side only:
  the sim models no DC-DC efficiency, so the bus input current is
  unknown and strictly greater than 1,722 mA (§8.13) — the §8.9 input
  connector and its protection must not be sized from it. These are
  sim outputs, not measurements. The display is 85% of the budget.

Missing inputs — the budget cannot close until these exist:
- **DC-DC efficiency / bus input current:** the sim has no efficiency
  term, so no bus input current can be quoted (§8.13). No efficiency
  figure is invented here.
- **Mode table:** the sim has one operating point. Chart-load, AIS-load,
  and display-brightness modes do not exist; the i.MX 8M Plus has a 4.5 W
  point and no floor/peak. No per-mode figure exists.
- **Thermal check:** no thermal model exists against the −15 °C to
  +55 °C datasheet range. The 41.32 W point — and the 35 W panel — have
  not been checked against the case. The panel itself is not in the BOM,
  so its thermal behaviour is doubly unknown.
- **Display power is a sim input, not a measured figure:** 35.0 W is
  asserted by the sim, not by a panel datasheet.

**No deployability claim is stated in this spec.** Any claim the
workstation deploys on a bridge before the mode table + thermal check
exist would be invented.

## 6. Power budget (sim outputs, not measurements)

| Quantity | Value | Source |
|---|---|---|
| Total load, single operating point | 41.32 W | Power sim (live re-compute 2026-12-09) |
| Bus load current | 24 V → 1,722 mA (41.32 W load) | Power sim — load-side only |
| Bus input current | **Unknown — strictly > 1,722 mA** | — (sim models no DC-DC efficiency, §8.13) |
| NXP i.MX 8M Plus SoC | 4.5 W | Power sim |
| LPDDR4X ×2 | 0.6 W | Power sim |
| eMMC | 0.2 W | Power sim |
| GbE PHY ×4 | 0.72 W | Power sim |
| 27-inch IPS display | 35.0 W | Power sim (panel not in BOM — §2) |
| NMEA 2000 controller | 0.05 W | Power sim |
| Wi-Fi module | 0.25 W | Power sim |
| Mode table | **Unknown** | — (gap 4) |
| Thermal check vs −15 °C to +55 °C | **Unknown** | — (gap 4) |

No power figure in this spec overrides any datasheet claim, because the
datasheet makes no power claim beyond "24VDC IEC 60945". The sim is what
the mode table expands; §5.7 is the acceptance test for closing it.

## 7. Chart/feed budget (targets, not measurements)

| Quantity | Value | Source |
|---|---|---|
| NMEA 2000 PGNs consumed | 9 (§5.2) + 8 AIS (§5.3) | This spec |
| AIS targets held | **Unknown — no target-count target exists** | — (gap 5) |
| PGN ingest rate / bus load at 250 kbps | **Unknown** | — (gap 5) |
| Chart load (S-57 cells held / render time) | **Unknown** | — (gap 5) |
| S-101 reader | **Does not exist** | — (§5.4) |
| AIS stale threshold | 2× reporting interval (**PROPOSED**, N5 confirms) | §5.6 |
| Source update intervals (GNSS/heading/depth/AIS) | **Undecided (N5)** | — (gap 5) |

The PGN sets are the contract the ingest design is budgeted against.
They are not benchmarks. V6's harness measures the load model; until
then, no throughput, latency, or target-count figure is claimed. A
workstation that sustains fewer AIS targets at the target latency is
still a result — the spec does not pre-decide the outcome.

## 8. Open decisions and gaps

1. **V1 remainder (datasheet chart-line refresh)** — open; the datasheet
   still reads "S-57/S-63 encrypted ENC charts" (line 19, blob
   `041e5ad4`) with no S-100 line. This spec is the S-100 readiness note
   V1 asked for; the datasheet edit itself is a separate small PR.
   The Liberia "S-100 ready" warning (V1 note, 2026-11-13 research) is
   carried, not reproduced here.
2. **V2 remainder (sensor-network contract implementation)** — open; eos
   CAN FD capability read before any reuse claim; parser design for the
   §5.2/§5.3 PGN sets + the 0183 sentence set (GGA-only today). NMEA
   2000/0183 precedence when both carry the same datum — undecided (N5).
3. **V3/V6 (EoSim maritime feed loop)** — open; maritime.py emits no
   NMEA and no AIS feed. Depends on the V2 contract shape this spec
   enables. V8 fixtures it with S-101 Ed 2.0.0 test datasets via the
   GDAL 3.14 read driver.
4. **V4/V7 (regulatory watch)** — open; MSC 112 meets 14–18 Dec 2026 —
   the EBP framework outcome and the R-Mode performance-standards
   decision are due that week and are the next naval step's read, not
   this spec's. V7's R-Mode resilient-PNT watch (ITU-R WP 5B report on
   R-Mode over VDES, finalised 18–27 Nov 2026) and V5's VDES bearer
   <redacted> eNet) are carried, undecided.
5. **N5 (AIS/ingest decisions)** — open: AIS stale-threshold
   confirmation; CPA/TCPA scope (F12); route-import PGN 129285;
   binary/safety AIS PGNs (129795/129797/129798/129801/129802/129811/
   129812); source update intervals; NMEA 2000 vs 0183 precedence.
6. **eAIS-Pro internals** — open; no eAIS-Pro BOM or datasheet exists in
   this directory. The peer contract here names the PGN exchange only;
   the peer's own Specify slice is a later step. The IEC 61993-2 pin is
   a datasheet family-table pin, not a verified peer design.
7. **S-63 key handling + USB-C PD role** — open; the ATECC608B S-63
   key-store role is PROPOSED (§5.4); permit handling is unspecified;
   the TPS65988 host/device role is UNVERIFIED.
8. **Memory attachment (§2)** — which memory hangs off which processor
   is UNVERIFIED; confirm against the schematic before layout.
9. **BOM gaps:** no display panel, no enclosure, no NMEA 2000 drop
   cable/connector, no 24 VDC input connector — the BOM covers the
   compute board, not the bridge system. A system-level BOM must be
   created at bundle stage; no system cost figure is claimed in this
   spec. The $106.65 total is board-only.
10. **S-102 watch** — S-102 bathymetry is not a v1 chart layer (§5.4);
    Sweden's 2026 public-fairway plan is carried as a watch item.
11. **IEC 61174 Ed 5 forecast conflict** — UNVERIFIED (§5.4); no date
    pinned. The conflict is the standing watch, not a decision.
12. **N1–N4 remainder — bundle stage:** this spec completes the Specify
    slice; the Build slice (board, firmware, sim, chart reader) follows
    V2/V3/V6/V8.
13. **Bus input current / DC-DC efficiency** — open; the power sim
    computes `total/24*1000` on the 41.32 W load with no DC-DC
    efficiency term anywhere, so its 1,722 mA is load-side current at
    an unstated 100% efficiency. The true 24 V bus input current is
    unknown and strictly greater than 1,722 mA; no efficiency figure
    is invented here. The §8.9 24 VDC input connector and its
    protection must be rated from the input current once an
    efficiency is pinned — not from 1,722 mA.
14. **U7 radio generation / package — confirm** — `bom.csv:8` claims
    "Wi-Fi 6 + BLE" for an ESP32-S3 part (`ESP32-S3-WROOM-1`). Flagged
    from general knowledge, not a first-party Espressif datasheet
    read: the ESP32-S3 may be an 802.11 b/g/n part, with Wi-Fi 6 on
    the ESP32-C5/C6 line — confirm the radio generation against the
    Espressif datasheet before the visibility leg is specified; until
    then "Wi-Fi 6" is CARRIED from the BOM, not asserted (§2, §4,
    §5.1). The row also disagrees with itself: `Value` `ESP32-S3` and
    `Footprint` `QFN56` (the bare SoC) against `MPN`
    `ESP32-S3-WROOM-1` (a module) — the placeable part and package
    must be confirmed before layout. Pre-existing in the BOM, not
    introduced by this spec; U7 is never a navigation input.

## 9. Traceability

- Growth backlog **V1** (S-100 readiness note + datasheet chart-line
  refresh, size S, home eCAD) — **this spec IS the readiness-note half
  of V1.** Seam: starting — a developer gets a specified reference
  design instead of a blank page; the S-57→S-101 path is written down
  before the 1 Jan 2029 cliff. The datasheet edit is the open remainder
  (§8.1).
- Growth backlog **V2** (naval sensor-network interface contract, size
  S inventory + M parser design, home eos + eNet + eCAD) — **the
  inventory half is executed in §5.2/§5.3 of this spec** (PGN sets,
  AIS handling, 0183 sentence list). The parser design is the open
  remainder (§8.2).
- Growth backlog **V3** (EoSim maritime simulation, size M, home EoSim)
  — **open**; depends on the V2 contract shape this spec enables.
- Growth backlog **V7** (R-Mode resilient-PNT watch, size S) — **carried**
  in §8.4; the watch itself is not this spec's deliverable.
- Growth backlog **V8** (S-101 test-dataset + GDAL fixture for the V6
  harness, size S) — **carried** in §5.4/§8.3; the fixture lands with
  the harness, not with this spec.
- Queue items **N1–N4** (Specify slice: platform pin, NMEA 2000 PGN
  contract, AIS handling, chart path) — **executed in §5 of this
  spec.**
- Pipeline stage after this step: naval-maritime moves selected →
  **specified** (register update is the loop's bookkeeping, not this PR).

---

*Signature: av_mando*
