# eEnvStation — Specify-Stage Use-Case Spec

> **Status:** Specify stage — domain step, environment-climate roster step (pointer 25 → 26), 2026-12-03.
> **Source datasheet:** `eSmartCity_CAD_Design/urban_infrastructure/product_datasheet.md`, v1.0 2026-06-03, blob `9d06cba2`, 979 B, read live 2026-12-03.
> **Source BOM:** `eSmartCity_CAD_Design/urban_infrastructure/bom.csv`, blob `c6643c31`, 1,075 B — this BOM is eTrafficCtrl's, NOT eEnvStation's (§2). No eEnvStation BOM exists.
> **Sibling-lineage peer:** eCS-200, `eSmartCity_CAD_Design/civic_sensing/product_datasheet.md`, v1.0 2026-08-08, blob `7c4f5a9d`, 1,383 B, read live 2026-12-03.
> **Gateway peer:** eIoT-GW, `eSmartCity_CAD_Design/telecom/product_datasheet.md`, v1.0 2026-06-03, blob `d8d5ad4f`, 811 B, read live 2026-12-03.
> **Traffic-emissions context peer:** eTrafficCtrl, same urban-infrastructure datasheet (§1).
> **Source register:** `~/workspace/embeddedos-daily/state.json`, `domains.items.environment-climate` (hardware use case, pipeline stage "selected", last researched 2026-11-20).
> **Source rule:** every factual claim in this spec comes from the live datasheet, the peer datasheets above, the register, or growth-backlog entries EN1–EN6 (2026-11-07, 2026-11-20), or is labelled **PROPOSED**. Nothing else is asserted as a datasheet fact.
> Pins re-verified against a first-party read on 2026-12-03 are marked **VERIFIED**; pins carried from EN2/EN5 without a fresh read are marked **CARRIED**; anything that could not be verified is marked **UNVERIFIED**. This spec certifies nothing.

## 1. Product summary (datasheet)

eEnvStation is an environmental monitoring station — the environment-climate
reference product. That is the whole of what the datasheet says about it: one
bare row in the urban-infrastructure family table, pinned only to "EN 15267",
with no sensor set, no MCU, no comms, no power, and no spec table. The
register's use case gives it shape: a three-unit co-located ambient-air
monitoring mesh at one street-canyon site, plus one distant node for the
spatial gradient, reporting the hourly European AQI to a city dashboard.

| Parameter | Datasheet value |
|---|---|
| Model | eEnvStation — environmental monitoring station |
| Standard (as listed) | EN 15267 (bare pin — corrected §5.7) |
| Sensors | None listed (decided §5.3) |
| MCU | None listed (PROPOSED §5.4) |
| Comms | None listed (decided §5.2) |
| Power | None listed (frame §5.5, not closed) |
| Spec table | None — added by this PR as the EN2 completion (§5, datasheet edit) |

## 2. Hardware inventory

There is no eEnvStation BOM. The `bom.csv` in the product directory
($135.80: NXP i.MX 8M Plus, 8 GB LPDDR4X, 64 GB eMMC, Quectel EC25-AF,
Autotalks TEKTON3-B, ESP32-S3) is eTrafficCtrl's — every line matches the
eTrafficCtrl spec table in the same datasheet. **Do not cost eEnvStation
from it.** The sensor set below is therefore a spec decision (§5.3), not a
BOM fact; part numbers, buses, and costs are all TBD at bundle stage.

| Channel | Role | Basis |
|---|---|---|
| PM2.5 / PM10 | Particulate matter, ambient air | §5.3 — CEN/TS 17660-2:2024 scope |
| NO2 | Nitrogen dioxide, ambient air | §5.3 — CEN/TS 17660-1:2021 scope |
| O3 | Ozone, ambient air | §5.3 — CEN/TS 17660-1:2021 scope |
| CO2 | Carbon dioxide, combustion-activity indicator | §5.3 — CEN/TS 17660-1:2021 Annex B guidance |
| Temperature / RH | Meteorological context + sensor compensation | §5.3 |
| Pressure | Meteorological context | §5.3 |
| Wind | Meteorological context (speed + direction) | §5.3 — siting height TBD |
| Reference channel | In-situ recalibration + drift answer | §5.6 — eCS-200 lineage (datasheet fact) |

Notes:
- No accuracy figure for any channel exists in any eEnvStation source.
  Confirm each sensor's accuracy and calibration procedure against the vendor
  part datasheet before PCB layout. **Do not quote accuracies until then.**
- No sensor part has been selected. The eCS-200 lineage (PM1/2.5/4/10, CO2,
  NO2, ozone, VOC per its datasheet) is the selection starting point, not a
  parts list — eCS-200 also carries noise and pedestrian-flow sensing that
  eEnvStation does not.
- UFP and black carbon are **NOT** in the base sensor set — decided §5.3.

## 3. Feature list the hardware needs

Source column: D = datasheet, P = peer datasheet (eCS-200 / eIoT-GW /
eTrafficCtrl), R = register use case, S = this spec (decided §5),
P2 = PROPOSED (not in any source; needs a decision before it becomes a
requirement).

| # | Feature | Source | Hardware it exercises |
|---|---|---|---|
| F1 | PM2.5/PM10 sensing, three co-located units + one distant node | R, S | Sensor set (§2), MCU |
| F2 | NO2 + O3 gas sensing | R, S | Sensor set (§2), MCU |
| F3 | CO2 sensing (combustion-activity indicator) | R, S | Sensor set (§2), MCU |
| F4 | T/RH/pressure/wind meteorological context | R, S | Sensor set (§2), MCU |
| F5 | LoRaWAN uplink to eIoT-GW | R, S | MCU, gateway |
| F6 | NB-IoT fallback (node-side capability) | P (eCS-200), S | MCU, gateway — gateway side OPEN (§5.2) |
| F7 | Hourly European AQI reporting to the city dashboard | R, S | Gateway, dashboard |
| F8 | Reference-channel drift answer: periodic in-situ recalibration + drift alarm | P (eCS-200), S | Reference channel, MCU, gateway |
| F9 | Safe state: flag readings invalid/stale + drift alarm; never synthesize concentrations; never clear an exceedance on stale data | R (decided §5.6) | MCU + all sensors, gateway, dashboard |
| F10 | Solar or PoE power (frame only — no figure claimed) | P (eCS-200), S | Power path — TBD (§5.5) |
| F11 | Traffic-emissions context from eTrafficCtrl (correlation use only) | P (eTrafficCtrl), S | Gateway / dashboard (no node part) |
| F12 | Secure update path for node firmware | P2 — no update path exists in any source | (no part selected) |

F12 is **PROPOSED** only: no update path exists in any eEnvStation source.
It is listed so the gap is visible — the EN 15267-1 certification path (§5.7)
will require the node to answer how its software is maintained — not as a
requirement yet.

## 4. Protocols and interfaces

| Link | Protocol / shape | Source |
|---|---|---|
| Node ↔ gateway | LoRaWAN, EU868 first (§5.2); NB-IoT fallback, node-side | R, P, S |
| Node ↔ sensors | Per-part buses — **PROPOSED**, confirm each against vendor part datasheets before PCB layout | P2 |
| Node ↔ power | Solar in / PoE — **PROPOSED frame** (§5.5) | P, P2 |
| Gateway ↔ network server | Placement undecided — EN1 decides whether the network server is gateway-hosted or cloud-hosted; this spec does not fix it | P2 |
| Gateway ↔ dashboard | Hourly European AQI reporting; exceedance flags carried with the reading, never cleared on stale data (§5.6) | R, S |
| Station ↔ eTrafficCtrl | Context only — traffic-emissions correlation at the dashboard; no node-to-node link | P, S |

Constraints carried from the register and live verification (2026-12-03):
- The air-quality sensor-system contract does not exist in eos/eNet today
  (EN1, still open): no CEN/TS 17660 contract shape, no data-quality-flag
  model, no drift/recalibration hook. This spec's §4/§5 are the contract
  EN1 builds against.
- The EoSim air-quality harness does not exist today (EN3, still open):
  `eosim/core/domains.py` still lists FIWARE / oneM2M / IEEE 2413 for the
  smart-city profile (verified live 2026-12-03 — 3 FIWARE hits incl.
  `domains.py`); `air_quality_monitor` in `smart_city.py` is still a
  Gaussian random walk on a single AQI number. The harness exercises §5.1
  topology and §5.6 safe state in sim once EN1 fixes the contract shape.
- The GBON weather-station contract does not exist today (EN4, still open):
  the T/RH/pressure/wind half of §2 has no eNet contract to build against.
  EN4 is the weather half; this spec fixes the station's meteorological
  channels, not the GBON contract.
- No environment/climate hop is walkable in the hardware self-check set until
  EN1 + EN3 land (register self-check note). The chain runs the station in
  EoSim first (EN3), the same pattern as energy-power.

## 5. EN2 first gate — decisions executed in this spec

### 5.1 Topology — DECIDED: three co-located units at one street-canyon site + one distant gradient node

**Three identical units co-located at one street-canyon site, plus one
distant node for the spatial gradient. The demonstrator IS the
classification test arrangement.**

Rationale (all figures from live sources):
- The CEN/TS 17660 test rule needs three identical systems per site/season:
  the co-located trio is the test, so each unit is classified individually
  under CEN/TS 17660-1 (gases) and -2 (PM) — the class is a per-system
  result, not a property of the mesh.
- Honest scope limit, stated plainly: CEN/TS 17660-1 applies to sensor
  systems used as **individual systems** and "does not apply to sensor
  systems as part of a sensor network"; its Annex A gives information on the
  use of sensor systems as nodes in a sensor network. The three-unit
  deployment is therefore a test arrangement of three individually
  classifiable systems plus a network deployment — **do not claim the mesh
  itself is classified**. The classification claim, when made, is per unit.
- The distant node exists for the spatial gradient only: it measures the
  same channels away from the canyon, so the dashboard can separate
  street-level concentrations from the urban background. It is not part of
  the three-unit test, and its data is never averaged into the co-located
  trio's readings.
- Open: the co-location distance between the three units, the distant node's
  distance from the canyon, and the siting height — deployment questions for
  the bundle stage, once EN1 fixes the siting rules.

### 5.2 Gateway — DECIDED: eIoT-GW as the LoRaWAN gateway peer; NB-IoT gateway support OPEN

**eIoT-GW is the gateway peer. LoRaWAN is the primary uplink. NB-IoT is a
node-side fallback whose gateway side is undecided.**

Rationale (all figures from live sources):
- eIoT-GW's datasheet lists LoRaWAN among its protocols (with Zigbee,
  Z-Wave, BLE, Wi-Fi 6, 4G LTE), on an NXP i.MX 8M Plus at 12 VDC / 15 W.
  It is the only org gateway with a LoRaWAN line in its datasheet.
- **Correction recorded here:** eIoT-GW's datasheet lists **no NB-IoT
  line** — its cellular leg is 4G LTE. The NB-IoT fallback is a node-side
  capability carried from the eCS-200 lineage ("LoRaWAN with NB-IoT
  fallback", eCS-200 datasheet). Whether eIoT-GW terminates NB-IoT, or the
  NB-IoT leg goes to a different network-server path, is **OPEN** — do not
  assert eIoT-GW does NB-IoT until its datasheet says so.
- Region: EU868 first (the deployment lane is the EU AAQD regime, §5.7).
  Other LoRaWAN regions are unpinned — the register names no deployment
  outside the EU lane.
- Open: evaluate the NB-IoT gateway leg at bundle stage. Deciding evidence:
  eIoT-GW's NB-IoT support (or the alternate network-server path), and the
  cost of the EoS-native integration vs the LoRaWAN-only path.

### 5.3 Sensor set — DECIDED: PM2.5/PM10, NO2, O3, CO2 + T/RH/pressure/wind; UFP + black carbon NOT in the base set

**The base sensor set is PM2.5/PM10, NO2, O3, CO2, temperature, relative
humidity, pressure, and wind. UFP and black carbon are excluded from the
base set.**

Rationale:
- PM2.5/PM10, NO2, O3 are the CEN/TS 17660 scope: -1 covers gaseous
  pollutants in ambient air (O3, NO/NO2/NOx, CO, SO2, benzene), -2 covers
  PM10 and PM2.5. The set is what the classification test can classify.
- CO2 stays in the set as a combustion-activity indicator: CEN/TS 17660-1
  Annex B gives guidance on the testing of CO2 sensor systems, although CO2
  is not a Directive 2008/50/EC regulated pollutant. The CO2 channel is an
  indicator, not a compliance measurement — do not present it as one.
- UFP + black carbon decision — **DECIDED, excluded from the base set**:
  no CEN/TS 17660 classification exists for UFP or black-carbon sensor
  systems (the -1/-2 scopes above do not cover them), and Directive (EU)
  2024/2881's UFP/black-carbon duties fall on Member States' monitoring
  networks, not on a single station's sensor set. The monitoring-duty
  question belongs to the EN1 contract (which channels a network must carry),
  not to this station's BOM. If a future 17660 part or an EN1 decision adds
  them, the set reopens — the exclusion is a scope decision, not a claim
  they do not matter.
- Wind siting (height, exposure) is TBD at bundle stage; the GBON weather
  half (EN4) fixes the meteorological contract the station reports against.
- Sensor accuracies: OPEN (§2) — no figure in any source.

### 5.4 MCU — PROPOSED: STM32U575 from the eCS-200 lineage

**STM32U575 Cortex-M33 is the proposed MCU, carried from the eCS-200
lineage. It is PROPOSED, not a datasheet fact for eEnvStation.**

Rationale: eCS-200's datasheet names the STM32U575 as its controller, for
the same channel set (PM, CO2, NO2, ozone) on the same LoRaWAN/NB-IoT
uplink shape. Reusing the sibling lineage keeps one constrained-MCU class
across the org's air-quality nodes and gives EN1 a concrete target to
contract against. Confirm the part against the channel count, the
reference-channel interface, and the power frame (§5.5) before PCB layout;
if it does not fit, the MCU decision reopens — nothing else in this spec
depends on the part number.

### 5.5 Power budget — FRAME STATED, NOT CLOSED

Known quantities (from live sources):
- eCS-200 lineage frame: solar with 14-day autonomy, or PoE where
  available (eCS-200 datasheet). This is the frame eEnvStation inherits
  **as a proposal**, not a measured figure for this station.
- No eEnvStation power figure exists in any source: no panel size, no cell,
  no node draw, no uplink cadence, no duty-cycle model.

Missing inputs — the budget cannot close until these exist:
- **Node average draw:** no figure in any source.
- **Uplink cadence:** EN1 decides it. Hourly European AQI reporting (§7) is
  the reporting cadence, not the uplink cadence — do not use it as the
  uplink cadence until EN1 confirms it.
- **Autonomy target:** the eCS-200 14-day figure is a lineage proposal;
  whether the street-canyon deployment needs it is a bundle-stage decision.

**No battery-life or autonomy figure is stated in this spec.** Any runtime
claim before the draw is measured would be invented.

### 5.6 Safe state — DECIDED: flag invalid/stale + drift alarm; never synthesize, never clear an exceedance on stale data

**The safe state is decided as follows (the register's proposed state,
decided here):**
- A reading is **stale** when no uplink has arrived for **2× the configured
  uplink cadence (PROPOSED threshold — EN1 confirms the cadence)**.
- A reading is **invalid** when its sensor reports a fault, when the
  reference channel disagrees with it beyond the drift threshold, or when
  its data is stale. The drift threshold itself is undecided — EN1 fixes
  the numeric threshold; this spec fixes only that disagreement raises the
  alarm, not the number.
- On invalid/stale data, sensor fault, reference-channel disagreement, or
  link loss: the node flags the reading invalid/stale; the gateway **raises
  the drift alarm** and stops treating the reading as current; the dashboard
  shows the reading as **invalid/stale, never as last-good-as-current**.
- **Never synthesize concentrations.** A missing, faulty, or drifting
  channel produces no number — no interpolation, no model fill, no
  neighbour-node substitution. The distant gradient node is not a substitute
  for a failed co-located unit.
- **Never clear an exceedance on stale data.** An exceedance flag, once
  raised on fresh data, stays raised until fresh data clears it. Stale data
  cannot clear it, and the absence of data is not evidence of clean air.
- The reference channel is the drift answer: periodic in-situ recalibration
  per the eCS-200 lineage, against the reference methods pinned in §5.7
  (EN 14211:2024, EN 14625:2024, EN 14626:2024, EN 12341:2023).

### 5.7 Standards pin — PINNED

| Standard | Pin | Basis |
|---|---|---|
| CEN/TS 17660-1:2021 (2021-12-22) — Air quality, performance evaluation of air quality sensor systems, Part 1: Gaseous pollutants in ambient air | **Pinned** | **VERIFIED 2026-12-03** (CEN/TC 264 published-standards list, first-party): WI=00264179, publication 2021-12-22. Scope: O3, NO/NO2/NOx, CO, SO2, benzene; individual systems, Annex A network guidance. |
| CEN/TS 17660-2:2024 (2024-12-04) — Part 2: Particulate matter in ambient air | **Pinned** | **VERIFIED 2026-12-03** (same CEN/TC 264 list): WI=00264208, publication 2024-12-04. Scope: PM10 and PM2.5. |
| EN 15267-1:2023 (2023-07-05) — Assessment of air quality monitoring equipment, Part 1: General principles of certification | **Pinned** — corrects the datasheet's bare "EN 15267" | **VERIFIED 2026-12-03** (same CEN/TC 264 list): WI=00264219, publication 2023-07-05. |
| EN 15267-2:2023 (2023-07-05) — Part 2: Initial assessment of the manufacturer's QMS and post-certification surveillance | **Pinned** | **VERIFIED 2026-12-03** (same CEN/TC 264 list): WI=00264220, publication 2023-07-05. |
| EN 15267-3:2023 / -4:2023 | **EXCLUDED as ambient pins** | **VERIFIED 2026-12-03** (same list): -3/-4 are performance criteria and test procedures for stationary automated measuring systems for continuous / periodic monitoring of emissions from **stationary sources** — stack monitoring, not ambient air. |
| IEC 61010-1:2010+AMD1:2016 CSV, Ed. 3.1 — Safety requirements for electrical equipment for measurement, control, and laboratory use, Part 1 | **Pinned** (design baseline) | **VERIFIED 2026-12-03** (IEC webstore, first-party): consolidated version, Edition 3.1, publication 2017-01-10. Note: the webstore lists stability date **2026** — the edition's stability window has passed; re-check for a successor edition at bundle stage before freezing the pin. |
| EN 14211:2024 — Ambient air, standard method for NO2/NO by chemiluminescence | **Pinned** (reference channel, NO2) | **VERIFIED 2026-12-03** (CEN/TC 264 list): WI=00264199, publication 2024-12-18. |
| EN 14625:2024 — Ambient air, standard method for O3 by UV photometry | **Pinned** (reference channel, O3) | **VERIFIED 2026-12-03** (CEN/TC 264 list): WI=00264198, publication 2024-12-18. |
| EN 14626:2024 — Ambient air, standard method for CO by NDIR spectroscopy | **Pinned** (reference channel, CO) | **VERIFIED 2026-12-03** (CEN/TC 264 list): WI=00264201, publication 2024-12-18. |
| EN 12341:2023 — Ambient air, standard gravimetric method for PM10/PM2.5 | **Pinned** (reference channel, PM) | **VERIFIED 2026-12-03** (CEN/TC 264 list): WI=00264184, publication 2023-08-09. |
| Directive (EU) 2024/2881 (AAQD recast) — in force 10 Dec 2024, transposition by 11 Dec 2026, new limits from 1 Jan 2030 (PM2.5 annual 25 → 10 µg/m³) | **Pinned** (regulatory frame, not a compliance claim) | **CARRIED** from EN5 (2026-11-20, verified then); corroborated 2026-12-03 by a secondary read (transposition deadline 11 Dec 2026). EN6 watch fires 11 Dec 2026 — noted, not this step. |

Caveat (honest): the CEN/TS 17660 pins are Technical Specifications, not
ENs — the EN6 watch tracks the conversion-to-EN decision (two-year point
reached Oct 2026). If 17660 converts to an EN, EN1/EN2 re-pin to the EN
edition. Until then the TS editions above are the pin.

### 5.8 Classification target — TARGET, NOT CLAIMED: Class 1 per CEN/TS 17660-1/-2

**Target: Class 1** — the highest 17660 performance tier, suitable for
indicative measurements as defined in the EU Air Quality Directive. The
target is what the three-unit co-located test (§5.1) is designed to
demonstrate; **no class is claimed** until the lab + field test programme
runs and a unit is classified. A unit that tests at Class 2 or 3 is still a
result — the spec does not pre-decide the outcome. The EN-conversion watch
(EN6) may change what the class is called; the target does not change what
the hardware must do.

### 5.9 Sensor accuracies — OPEN, NOT DECIDED

No accuracy figure for any channel exists in any eEnvStation source.
Confirm each sensor's accuracy — and the calibration procedure for the gas
and PM channels — against the vendor part datasheets before PCB layout.
**Do not quote accuracies until then.**

## 6. Power budget (frame, not datasheet claims)

| Quantity | Value | Source |
|---|---|---|
| Power frame | Solar with 14-day autonomy, or PoE where available | eCS-200 lineage — PROPOSED frame |
| Node average draw | **Unknown** | — (gap 4) |
| Uplink cadence | **Undecided (EN1)** | — (gap 4) |
| Autonomy target | **Undecided until draw is known** | — (gap 4) |

No power figure in this spec overrides any datasheet claim, because the
datasheet makes no power claim. The frame is what EN1 fills in; §5.5 is the
acceptance test for closing it.

## 7. AQI reporting — hourly European AQI, exceedance discipline

- The gateway reports the **hourly European AQI** to the city dashboard,
  computed from fresh data only (§5.6).
- An exceedance is raised on fresh data and cleared only by fresh data
  (§5.6). The dashboard carries the exceedance flag with the reading; a
  stale or invalid reading never clears it and never produces an AQI value.
- The distant gradient node reports its own AQI; the dashboard shows the
  canyon AQI and the gradient AQI separately — never averaged into one
  number.

## 8. Open decisions and gaps

1. **EN1 (air-quality sensor-system contract)** — open; blocks node firmware
   and the EoSim harness. This spec's §4/§5 are the contract EN1 builds
   against.
2. **EN3 (EoSim air-quality harness)** — open per the register (2026-11-20),
   re-verified 2026-12-03 (domains.py still FIWARE/oneM2M/IEEE 2413);
   exercises §5.1 topology and §5.6 safe state in sim. Depends on the EN1
   contract shape this spec enables.
3. **EN4 (GBON weather-station contract)** — open; the T/RH/pressure/wind
   half of §2 has no eNet contract yet.
4. **Power budget (§5.5):** node average draw + uplink cadence + autonomy
   target — the budget is unclosed until EN1 fixes the cadence and a draw
   measurement exists.
5. **Sensor accuracies + calibration procedures (§5.9)** — vendor datasheet
   reads needed.
6. **BOM creation:** no eEnvStation BOM exists — the directory's bom.csv is
   eTrafficCtrl's. A parts list with costs, buses, and enclosure must be
   created at bundle stage; no cost figure is claimed in this spec.
7. **NB-IoT gateway leg (§5.2)** — eIoT-GW's datasheet carries no NB-IoT
   line; decide the termination path at bundle stage.
8. **Drift threshold (§5.6)** — the numeric reference-channel disagreement
   threshold is EN1's to fix.
9. **Siting:** co-location distance, distant-node distance, wind-sensor
   height — deployment questions for the bundle stage.
10. **F12 update path** — no update path exists in any source; needed before
    the EN 15267-1 certification path can be exercised on the node.
11. **IEC 61010-1 successor check** (§5.7) — stability date 2026 has passed;
    re-check for a new edition at bundle stage.
12. **EN2 remainder — eAQ-Pro resolution:** eAQ-Pro is a separate bare row
    (PM2.5, CO2, VOC, EN 15267) in the eIndustrial infrastructure-equipment
    datasheet, 919 B, v1.0 2026-06-03. This spec does **not** merge it into
    eEnvStation and does **not** delete it — naming the air-quality unit or
    deleting the row is a separate EN2 decision, still open.
13. **EN6 (AAQD transposition + 17660 conversion watch)** — fires
    11 Dec 2026; not this step. If transposition lands or 17660 converts to
    an EN, EN1/EN2 re-pin.

## 9. Traceability

- Growth backlog **EN1** (CEN/TS 17660 sensor-system contract, size M, home
  eos/eNet) — **open**, verified live 2026-12-03 (no contract shape exists;
  EN3's domains.py drift is the visible symptom). This spec's §4 and §5 are
  the contract EN1 builds against; EN1 has no contract to build against
  until this spec exists.
- Queue item **EN2** (eEnvStation/eAQ-Pro datasheet completion + edition
  pin, size S) — **first gate executed in §5** and the datasheet edit in
  this PR (family-row pin corrected, eEnvStation spec section added); the
  eAQ-Pro resolution is the EN2 remainder (gap 12).
- Queue item **EN3** (EoSim air-quality harness, size S) — **open**,
  re-verified live 2026-12-03 (domains.py still FIWARE/oneM2M/IEEE 2413;
  `air_quality_monitor` still a Gaussian random walk on a single AQI
  number); depends on the EN1 contract shape this spec enables.
- Growth backlog **EN4** (GBON weather-station contract, size M, home
  eNet) — **open**, verified live 2026-11-20; the §2 meteorological channels
  are the hardware side EN4 contracts against.
- Growth backlog **EN5** (eEnvStation Specify-stage spec, size M, home
  eCAD-Hardware-Products) — **this spec IS the EN5 deliverable.** Seam 4.
  Seam + journey stage: Stage 1 (choosing hardware — topology, gateway,
  sensor set, MCU, power frame fixed in writing) + Stage 3 (building —
  EN1/EN3 have no contract to build against until the spec exists).
- Growth backlog **EN6** (AAQD transposition + 17660 conversion watch, size
  S, home eNet) — **feeds this spec**: the watch's transposition date
  (11 Dec 2026) is recorded in §5.7; the watch itself fires 11 Dec 2026
  (gap 13).
- Pipeline stage after this step: environment-climate moves selected →
  **specified** (register update is the loop's bookkeeping, not this PR).

---

*Signature: av_mando*
