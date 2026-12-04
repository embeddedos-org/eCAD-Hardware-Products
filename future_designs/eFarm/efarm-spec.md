# eFarm — Specify-Stage Use-Case Spec

> **Status:** Specify stage — domain step, agriculture roster step (pointer 22 → 23), 2026-12-02.
> **Source datasheet:** `future_designs/eFarm/product_datasheet.md`, concept status,
> no version/date line (blob `9eaa2186`, 2,332 B, read live 2026-12-02).
> **Source BOM:** `future_designs/eFarm/bom.csv` (blob `21c50286`, sums $65.10 —
> recomputed live 2026-12-02).
> **Source business plan:** `future_designs/eFarm/business_plan.md`
> (blob `6a1dc740`, read live 2026-12-02).
> **Source register:** `~/workspace/embeddedos-daily/state.json`,
> `domains.items.agriculture` (hardware use case, pipeline stage "selected",
> last researched 2026-11-19).
> **Source rule:** every factual claim in this spec comes from the live datasheet, BOM,
> business plan, register, or growth-backlog entries AG1–AG6 (2026-11-06, 2026-11-19),
> or is labelled **PROPOSED**. Nothing else is asserted as a datasheet fact.
> Pins re-verified against a first-party read on 2026-12-02 are marked **VERIFIED**;
> pins carried from AG2/AG5 without a fresh read are marked **CARRIED**; anything
> that could not be verified is marked **UNVERIFIED**. This spec certifies nothing.

## 1. Product summary (datasheet)

eFarm is a solar-powered LoRaWAN soil/crop sensor deployment for a 25-acre
smallholder cooperative farm — the agriculture reference product. One node per
acre sends soil and air readings over LoRaWAN to a shared gateway; crop-stress
and irrigation alerts reach the farmer's phone, with no cell tower required.
The donor tier is $1K to equip a 25-acre cooperative farm; the pitch is a $40
sensor under each acre. Target users are smallholder farmers in Sub-Saharan
Africa, South Asia, and Andean / Latin America, plus agronomy NGOs.

| Parameter | Datasheet value |
|---|---|
| MCU | STM32WL55 (built-in LoRa SX126x, ultra-low-power Cortex-M4) |
| Sensors | Capacitive soil moisture + EC (IP68); SHT41 air T/RH; BH1750 light; SCD41 NDIR CO₂ |
| Display | E-paper 2.13" (low duty cycle) |
| Power | 0.5 W solar panel + 18650 LiFePO4 cell + charger TBD (see §8.6 — the datasheet’s TI BQ24074 is INCOMPATIBLE with LiFePO4) |
| Enclosure | IP67, M12 sensor stub |
| Gateway | RAK7268V2 LoRaWAN concentrator (listed as "optional" in the datasheet — decided §5.2) |
| BOM target | ~$40 per node + shared $120 gateway (corrected §5.4) |

## 2. Hardware inventory (BOM)

All rows below are BOM facts (reference, description, cost). Interface assignments are
**PROPOSED** — the BOM and datasheet do not state bus assignments; confirm each
against the vendor part datasheet before PCB layout.

| Ref | Part | Role | Unit cost | Interface |
|---|---|---|---|---|
| U1 | STM32WL55JCI6 (ST) | LoRa MCU, built-in SX126x | $5.90 | — |
| U2 | Capacitive soil moisture + EC probe | Soil moisture + electrical conductivity, waterproof IP68 | $8.10 | Analog / digital **(PROPOSED — probe interface not stated)** |
| U3 | SHT41 | Air temperature / humidity | $1.60 | I²C **(PROPOSED)** |
| U4 | BH1750 | Light (lux) | $0.90 | I²C **(PROPOSED)** |
| U5 | SCD41 NDIR CO₂ | Carbon dioxide | $26.00 | I²C **(PROPOSED)** — optional variant, see §5.4 |
| U6 | 2.13" e-paper display | Status display, low duty cycle | $7.40 | SPI **(PROPOSED — bus not stated anywhere)** |
| PV1 | 0.5 W 6 V solar panel | Harvesting | $3.80 | — |
| BAT1 | 18650 LiFePO4 1500 mAh | Storage | $5.20 | Charge via LiFePO4-compatible charger, part TBD **(PROPOSED — BQ24074 is incompatible, see §8.6)** |
| ENC | IP67 PC enclosure | Enclosure | $6.20 | M12 sensor stub |
| **Total** | | | **$65.10** | Recomputed live 2026-12-02: 5.90 + 8.10 + 1.60 + 0.90 + 26.00 + 7.40 + 3.80 + 5.20 + 6.20 |

Notes:
- The SCD41 CO₂ sensor is $26.00 — **39.9%** of the $65.10 qty-1 total — and is the
  single cost decision in this spec (§5.4).
- The BOM names no charger IC, although the datasheet names the TI BQ24074 charger —
  which is **INCOMPATIBLE**: the BQ24074 is a single-cell Li-ion/Li-polymer charger
  with a fixed 4.2 V regulation voltage (TI SLUS810, verified 2026-12-04), while a
  LiFePO4 cell must never exceed 3.65 V. Charging this cell with the BQ24074 would
  overcharge it by ~0.55 V — a safety hazard, not a parts choice. The charger is
  uncosted and unselected (part TBD, see §8.6), so the $65.10 is a parts sketch,
  not a buildable BOM (see §8.6–§8.7).
- The BOM names no gateway: the RAK7268V2 is a shared $120 line in the business
  plan, not a per-node cost.
- The BOM names no crystal/oscillator, passives, connectors, PCB, M12 stub, or
  cables. None of those are costed.
- The business plan's "~$32 at 10k" is a carried estimate — no 10k pricing exists
  in any source; do not quote it as costed.

## 3. Feature list the hardware needs

Source column: D = datasheet, B = BOM, BP = business plan, R = register use case,
P = PROPOSED (not in any source; needs a decision before it becomes a requirement).

| # | Feature | Source | Hardware it exercises |
|---|---|---|---|
| F1 | Soil moisture + EC sensing, one node per acre | D, B, R | U2, U1 |
| F2 | Air temperature / humidity sensing | D, B, R | U3, U1 |
| F3 | Light (lux) sensing | D, B, R | U4, U1 |
| F4 | CO₂ sensing (SCD41) — CO₂-variant only after §5.4 | D, B | U5, U1 |
| F5 | LoRaWAN Class A uplink to the gateway | D, R | U1 |
| F6 | TR016 Relay hop for acres the gateway cannot hear | R | U1 (relay node), gateway |
| F7 | Gateway → phone app visibility: crop-stress + irrigation alerts | R, BP | Gateway, phone app |
| F8 | eAI crop-stress / drought prediction at the gateway / cloud side | D, R | Gateway / cloud (no node part) |
| F9 | E-paper status display on the node | D, B | U6, U1 |
| F10 | Solar harvesting + LiFePO4 storage | D, B | PV1, BAT1, U1 |
| F11 | Safe state: flag-stale + stop alerting on sensor fault, battery-low, or link loss; never recommend irrigation on stale data | R (decided §5.6) | U1 + all sensors, gateway, phone app |
| F12 | Traceability lot-coded records at the gateway / cloud (FSMA 204 model, §7) | P | Gateway / cloud (no node part) |
| F13 | Secure update path for node firmware | P — no update path exists in any source | (no part selected) |

F12/F13 are **PROPOSED** only: no traceability record-keeping and no update path
exist in any eFarm source. They are listed so the gaps are visible — F12 is the
gateway-side record pattern the cooperative needs for traceability, F13 is what
the ISO/FDIS 24882 pin (§5.7) will require the node to answer — not as
requirements yet.

## 4. Protocols and interfaces

| Link | Protocol / shape | Source |
|---|---|---|
| Node ↔ gateway | LoRaWAN Class A, EU868 first (§5.3); TR016 Relay hop where the gateway cannot hear directly | D, R |
| Node ↔ sensors | Per-part buses — **PROPOSED**, see §2 table | P |
| Node ↔ charger / cell | Solar in, LiFePO4 charge path, part TBD **(PROPOSED — charger not in BOM; BQ24074 incompatible, see §8.6)** | D, P |
| Gateway ↔ phone app | Visibility path (crop-stress + irrigation alerts); app + dashboard reuse eOffice + eAI per the business plan | R, BP |
| Gateway ↔ network server | Placement undecided — AG1 decides whether the network server is gateway-hosted or cloud-hosted; this spec does not fix it | P |

Constraints carried from the register and live verification (2026-12-02):
- The LoRaWAN backend does not exist in eos today (AG1, still open): 0× `STM32WL`
  hits in eos and in ebuild, and `lorawan` in eos is 2 hits, documentation-only
  (`docs/tutorials/wireless-stacks.md` + its doc-include test). The tutorial's
  LoRaWAN claim is contradicted by the tree.
- The STM32WL55 is new silicon for eos/ebuild — no BSP, no target, no radio
  driver exists today.
- The eAI prediction (AG4, still open) has no model, no contract, and no data
  shape: 0× `crop` and 0× `drought` hits in eAI, verified live 2026-12-02.
- No eFarm hop is walkable in the hardware self-check set until AG1 + AG3 land
  (register self-check note). The chain runs the node in EoSim first (AG3),
  the same pattern as energy-power.

## 5. AG2 first gate — decisions executed in this spec

### 5.1 Topology — DECIDED: LoRaWAN Class A star + TR016 Relay, not mesh

**Star + Relay is the topology. There is no mesh.**

Rationale (all figures from live sources):
- The datasheet's "LoRa mesh topology TBD" and "sensor mesh" tagline are
  corrected here: the deployment is a mesh of sensor *nodes*, the *network*
  is a star with Relay hops.
- The datasheet's "eIPC (LoRa mesh transport)" line is wrong and is corrected
  in the datasheet itself by this PR: eIPC carries no LoRa transport — 1 hit
  in eIPC, a `docs/manifest.json` mention only, verified live 2026-12-02.
  The transport is the AG1 LoRaWAN backend (eos/net + eNet contract + eSec
  key provisioning).
- A mesh would need a routing layer no source defines; LoRa Alliance TR016
  Relay is the standard mechanism for acres the gateway cannot hear (AG1
  evidence: TS014/TS018/TR016-1.0.0 + RP002-1.0.5).
- Open: the Relay-hop count and placement per farm layout — a deployment
  question for the bundle stage, once AG1 fixes the Relay model.

### 5.2 Gateway — DECIDED: RAK7268V2 primary; eIoT-GW alternative

**The RAK7268V2 is the gateway peer for the 25-acre farm. eIoT-GW stays the
named alternative for the EoS-native path.**

Rationale (all figures from live sources):
- The RAK7268V2 is the only gateway with a price ($120) and a coverage figure
  (~10 km radius) in any source (business plan).
- A 25-acre farm is ~0.10 km² (25 × 0.4047 ha) — one gateway's ~10 km radius
  covers the farm with large margin; no second gateway is needed for coverage.
- eIoT-GW has no eFarm figure in any source (no price, no coverage, no
  network-server placement). It cannot be the primary on evidence available.
- Open: evaluate eIoT-GW at bundle stage. Deciding evidence: its price,
  network-server placement, and the cost of the EoS-native integration vs the
  RAK7268V2's off-the-shelf path.

### 5.3 Region pin — PINNED: EU868 first; AS923/IN865 South-Asia lane; US915 listed

| Region | Pin | Basis |
|---|---|---|
| EU868 | **First region** | AG5 pin; the cooperative-farm lane deploys here first |
| AS923 / IN865 | **South-Asia lane** | AG5 pin; the datasheet's South-Asia target users |
| US915 | Listed, deployment order unpinned | Business plan lists the band; no deployment order is stated anywhere |

The business plan's regulatory path lists all four bands (EU868, US915, AS923,
IN865). The pin fixes the deployment order, not the band set: EU868 is what
AG1 implements first, AS923/IN865 follow for the South-Asia lane.

### 5.4 SCD41 cost decision — DECIDED: optional CO₂ variant; base node $39.10 meets the $40 target

**The SCD41 moves out of the base node into an optional CO₂ variant. The base
node is $39.10 at qty 1; the CO₂ variant is $65.10 at qty 1.**

Arithmetic (recomputed live 2026-12-02 from `bom.csv`):
- BOM as listed: **$65.10** at qty 1.
- Less SCD41 ($26.00): **$39.10** base node.
- The donor pitch ("a $40 sensor under each acre") now holds for the base node
  at qty-1 pricing. The CO₂ variant (F4) costs $65.10 at qty 1.
- The business plan's "~$32 at 10k" stays a carried estimate — no 10k pricing
  exists in any source.

Farm arithmetic — the $1K tier does NOT hold at qty-1 pricing:
- 25 base nodes: 25 × $39.10 = **$977.50**; + $120 gateway = **$1,097.50** —
  **$97.50 over** the $1,000 donor tier.
- 25 CO₂-variant nodes: 25 × $65.10 = $1,627.50 + $120 = **$1,747.50**.
- At the business plan's carried ~$32/node estimate the base farm would be
  25 × $32 + $120 = **$920** — inside the tier — but that estimate is
  unverified, so the tier is **CONDITIONAL, not met**. The shortfall needs a
  volume-pricing or scope answer before any donor claim is made (gap 13).

### 5.5 Power budget — FRAME STATED, NOT CLOSED

Known quantities (computed from live sources):
- Solar panel: 0.5 W peak (BOM PV1).
- Cell: 18650 LiFePO4, 1500 mAh → **4.8 Wh** at 3.2 V nominal (computed:
  1.5 Ah × 3.2 V).

Missing inputs — the budget cannot close until these exist:
- **Node average draw:** no figure in any source. No duty-cycle model, no
  per-mode draw, no sleep current is stated anywhere for the STM32WL55 node.
- **Uplink cadence:** AG1 decides it. The commercial analogue in the register
  (Seeed SenseCAP chain, 5-minute uplink) is an analogue only, not an eFarm
  figure — do not use it as the eFarm cadence until AG1 confirms it.

Budget frame (what AG1 + a node-draw measurement must fill in):
- Daily harvest (Wh/day) vs daily draw (uplink count/day × energy/uplink +
  sleep draw × 24 h + sensor + display duty cycles).
- The cell's 4.8 Wh is the sunless-day reserve; the number of sunless days it
  covers is undecided until the draw is known.
- **No battery-life figure is stated in this spec.** Any runtime claim before
  the draw is measured would be invented.

### 5.6 Safe state — DECIDED: flag-stale, never recommend irrigation on stale data

**The safe state is decided as follows (the register's proposed state, decided here):**
- A reading is **stale** when no uplink has arrived for **2× the configured
  uplink cadence (PROPOSED threshold — AG1 confirms the cadence)**.
- On stale data, sensor fault, battery-low, or link loss: the node flags the
  reading stale/invalid; the gateway **stops alerting** on that node; the phone
  app shows the reading as **stale, never as last-good-as-current**.
- **Never recommend irrigation on stale data.** An irrigation recommendation
  requires fresh data; a stale soil-moisture reading must not trigger watering.
- The eAI prediction (AG4) inherits the same rule: no prediction is issued or
  displayed from stale inputs.

### 5.7 Standards pin — PINNED

| Standard | Pin | Basis |
|---|---|---|
| ISO 11783-3:2026 Ed. 5 (2026-03) | **Pinned** | CARRIED from AG5 (2026-11-19, ISO first-party) — not re-read today |
| ISO/FDIS 11783-2 | Watch | UNVERIFIED — not re-read today; track to publication |
| ISO 25119-1/-2/-3/-4 WDs (2026-02-06) | **Pinned** | CARRIED from AG5 (2026-11-19) — not re-read today |
| ISO/FDIS 24882 (product cybersecurity) | **Pinned — promoted from DIS** | **VERIFIED 2026-12-02** (committee.iso.org + iso.org, first-party): stage **50.00**, FDIS registered **2026-10-22**; DIS approved for registration as FDIS 2026-10-19; 8-week FDIS ballot next. prEN ISO 24882 Under Approval at CEN, forecast vote 2027-01-04. This promotion is the AG6 watch feed. Position: design to the FDIS text; when it publishes it becomes the node's cybersecurity pin, replacing the EN 303 645-only pin (per AG6). Until publication, EN 303 645 stays the pinned baseline. |
| EN 50742 (safety of machinery — protection against corruption) | Watch only — **NOT pinned** | UNVERIFIED first-party: catalogue lists publication 19 Nov 2026 per the AG6 secondary guide; citation under the Regulation still requires an OJ decision. Verify against a first-party CENELEC read before pinning (AG6 remainder, gap 11). |
| ETSI EN 303 645 V3.1.3 | **Pinned** (baseline until 24882 publishes) | CARRIED from AG5 (2026-11-19); companions TS 103 701 V2.1.1 + TR 103 621 V2.1.1 noted |
| LoRaWAN L2 1.0.4 / RP002-1.0.5 | **Pinned** | CARRIED from AG5 (2026-11-19) |
| Regulation (EU) 2023/1230 (Machinery Regulation) | **Pinned — applies 20 Jan 2027** | **VERIFIED 2026-12-02** (UL, TÜV NORD, Hogan Lovells, Nemko): applies from **20 January 2027**, no transition period, replaces Directive 2006/42/EC. The industry request to defer the cybersecurity provisions to 11 Dec 2027 (to align with the CRA) has **not** been adopted. Zero harmonised standards cited as of early Nov 2026 (CARRIED from AG2) — re-check before bundle (gap 12). Design inputs from Annex III, not compliance claims: 1.1.9 protection against corruption, and 1.2.1(f) tracing log of interventions and safety-software versions, kept 5 years after each upload. |
| FSMA 204 (food traceability model) | **Design pattern — NOT a compliance claim** | **VERIFIED 2026-12-02** (FDA first-party + rule text summaries): 24-hour record production on request, electronic sortable spreadsheet in outbreak/recall situations, 2-year retention, traceability lot codes + KDEs at critical tracking events, 21 CFR Part 1 Subpart S. See §7 for the pattern and its limits. |

Caveat (honest): the Machinery Regulation's application date is 49 days out
at time of writing, with zero harmonised standards cited as of early Nov 2026.
A connected ag device ships into a conformity gap unless the AG6 watch is
kept — that is why the watch, not a one-off pin, is the standing mechanism.

### 5.8 Sensor accuracies — OPEN, NOT DECIDED

No accuracy figure for any sensor exists in any eFarm source. Confirm the
SHT41, SCD41, BH1750, and soil-moisture/EC probe accuracies — and the
calibration procedure for the soil probe — against the vendor part datasheets
before PCB layout. **Do not quote accuracies until then.**

## 6. Power budget (computed frame, not datasheet claims)

| Quantity | Value | Source |
|---|---|---|
| Solar panel (peak) | 0.5 W | B (PV1) |
| Cell capacity | 1500 mAh, LiFePO4 | B (BAT1) |
| Cell energy | 4.8 Wh at 3.2 V nominal | Computed (§5.5) |
| Node average draw | **Unknown** | — (gap 4) |
| Uplink cadence | **Undecided (AG1)** | — (gap 4) |
| Sunless-day reserve | **Undecided until draw is known** | — (gap 4) |

No power figure in this spec overrides any datasheet claim, because the
datasheet makes no power claim. The frame is what AG1 fills in; §5.5 is the
acceptance test for closing it.

## 7. Traceability model — FSMA 204 pattern (PROPOSED)

The FSMA 204 model is a **gateway/cloud-side record-keeping pattern** for the
cooperative, not a node requirement and not a compliance claim.

Verified facts (FDA first-party, read 2026-12-02):
- FSMA 204 is Section 204(d) of the FDA Food Safety Modernization Act,
  implemented by the Food Traceability Rule at 21 CFR Part 1, Subpart S
  (final rule November 2022).
- Covered entities keep traceability records (Key Data Elements at Critical
  Tracking Events, tied to a traceability lot code) and must make all required
  records available to FDA **within 24 hours** of a request — as an electronic
  sortable spreadsheet when FDA asks during an outbreak, recall, or other
  public-health threat. Records are kept for **2 years**.
- The compliance date is in flux: the original date was January 20, 2026;
  FDA proposed (August 2025, not final) moving it to July 20, 2028, and
  Congress has directed FDA not to enforce the rule before July 20, 2028
  (P.L. 119-37). Certain smaller farms are exempt from the spreadsheet
  requirement.

Pattern proposed for eFarm (PROPOSED — needs a decision before it becomes a
requirement):
- The gateway/cloud keeps lot-coded records per harvest batch (lot code +
  the node's readings that fed each irrigation decision), so the cooperative
  can answer a traceability request with a sortable record set in 24 hours.
- The 24-hour test is the acceptance bar: pick a lot, produce the record set
  within 24 hours.

Limits, stated plainly:
- FSMA 204 is US law, and it applies to foods on the Food Traceability List.
  The datasheet's farm lanes (Sub-Saharan Africa, South Asia, Latin America)
  are outside its jurisdiction — the pattern applies to export-facing produce
  into the US, and as a record-keeping model elsewhere. Do not present it as
  a requirement on the node or on the farmer.
- The compliance-date flux above is why this is a pattern to design toward,
  not a dated compliance claim.

## 8. Open decisions and gaps

1. **AG1 (LoRaWAN backend contract)** — open; blocks node firmware. This
   spec's §4/§5.1 are the contract AG1 builds against.
2. **AG3 (EoSim eFarm node harness)** — open per the register (2026-11-19);
   exercises §5.1 topology and §5.6 safe state in sim. The scenario-name
   drift (domains.py vs simulator names) persists per the register.
3. **AG4 (eAI crop-stress/drought prediction contract)** — open, verified live
   2026-12-02 (0× crop/drought in eAI). F8 has no model, no contract, and no
   data shape today.
4. **Power budget (§5.5):** node average draw + uplink cadence — the budget is
   unclosed until AG1 fixes the cadence and a draw measurement exists.
5. **Sensor accuracies + soil-probe calibration (§5.8)** — vendor datasheet
   reads needed.
6. **Charger IC selection — SAFETY, BQ24074 INCOMPATIBLE:** the datasheet names
   the TI BQ24074, but it cannot charge this cell: the BQ24074 is a single-cell
   Li-ion/Li-polymer charger with a fixed 4.2 V regulation voltage (TI SLUS810,
   verified 2026-12-04), while a LiFePO4 cell must never exceed 3.65 V — the
   BQ24074 would overcharge the 18650 LiFePO4 cell by ~0.55 V. Do not use it.
   Requirement for the replacement: CC/CV charging with a LiFePO4 charge profile,
   regulation voltage 3.65 V max, single-cell, solar-input tolerant (0.5 W 6 V
   panel). Part **TBD** — no replacement part is named here because no candidate
   has been verified against its vendor datasheet yet. Select a LiFePO4-compatible
   charger, verify it first-party, and price it, or the $39.10/$65.10 figures are
   incomplete.
7. **BOM completion:** crystal/oscillator, passives, connectors, PCB, M12
   stub, cables — none costed. The $39.10/$65.10 is a parts sketch.
8. **E-paper display bus + driver** — not stated anywhere; confirm against
   the display vendor's datasheet.
9. **Sensor bus assignments (§2)** — confirm each against vendor part
   datasheets.
10. **F13 update path** — no update path exists in any source; needed before
    the ISO/FDIS 24882 pin can be exercised on the node.
11. **EN 50742 first-party verification** (AG6 remainder) — verify the
    19 Nov 2026 publication against a first-party CENELEC read before pinning.
12. **EU 2023/1230 cited-standards re-check** before bundle — 49 days to
    application at time of writing, zero cited as of early Nov 2026.
13. **$1K tier shortfall ($97.50 at qty-1, §5.4)** — needs a volume-pricing or
    scope answer before any donor claim is made.
14. **eIoT-GW alternative evaluation** (§5.2) — deciding evidence: price,
    network-server placement, EoS-native integration cost.
15. **AG7 (EoSim domains.py agriculture profile correction)** — EoSim queue
    item, not this spec.
16. **AG2 remainder — the datasheet stays concept-stage:** the pin and the
    corrections are applied in this PR; the datasheet graduates to draft only
    when `kicad/` exists, per its own graduation checklist.

## 9. Traceability

- Growth backlog **AG1** (LoRaWAN Class A backend contract + implementation,
  size M–L, home eos/net + eNet + eSec) — **open**, verified live 2026-12-02
  (0× STM32WL in eos/ebuild; lorawan doc-only in eos). This spec's §4 and
  §5.1 are the contract AG1 builds against; AG1 has no contract to build
  against until this spec exists.
- Queue item **AG2** (eFarm datasheet completion + edition pin, size S) —
  **first gate executed in §5** and the datasheet + business-plan edits in
  this PR; the BOM-completion remainder is gaps 6–7. AG2 was the first gate
  for this Specify stage.
- Queue item **AG3** (EoSim eFarm node harness, size S) — **open** per the
  register (2026-11-19); exercises §5.1 and §5.6 in sim; depends on the AG1
  contract shape this spec enables.
- Growth backlog **AG4** (eAI crop-stress/drought prediction contract, size M,
  home eAI) — **open**, verified live 2026-12-02 (0× crop/drought in eAI).
  F8 is the hardware side AG4 contracts against.
- Growth backlog **AG5** (eFarm Specify-stage spec, size M, home
  eCAD-Hardware-Products) — **this spec IS the AG5 deliverable.** Seam 4.
  Seam + journey stage: Stage 1 (choosing hardware — gateway, region,
  sensor set, power frame fixed in writing) + Stage 3 (building — AG1/AG3
  have no contract to build against until the spec exists).
- Growth backlog **AG6** (ISO/DIS 24882 + EN 50742 cybersecurity watch, size S,
  home eNet) — **feeds this spec**: the watch's FDIS promotion (§5.7) is
  recorded here; the EN 50742 first-party verification remains the AG6
  remainder (gap 11).
- Queue item **AG7** (EoSim domains.py agriculture profile correction) —
  **open**, EoSim queue item, not this spec.
- Pipeline stage after this step: agriculture moves selected → **specified**
  (register update is the loop's bookkeeping, not this PR).

---

*Signature: av_mando*
