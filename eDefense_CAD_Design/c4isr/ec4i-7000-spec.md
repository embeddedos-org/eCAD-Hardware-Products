# eC4I-7000 — Specify-Stage Use-Case Spec

> **Status:** Specify stage — domain step, defence roster step (cycle 4, pointer 2), 2026-12-08.
> **Source datasheet:** `eDefense_CAD_Design/c4isr/product_datasheet.md`, v1.0 2026-08-08, blob `85e152e7`, 1,412 B, read live 2026-12-08.
> **Source BOM:** `eDefense_CAD_Design/c4isr/bom.csv`, blob `b4bb2929`, 1,790 B, total $1,830.12, read live 2026-12-08.
> **Source power sim:** `eDefense_CAD_Design/c4isr/simulation/power_budget_sim.py`, single operating point 54.0 W, read live 2026-12-08.
> **Source register:** `~/workspace/embeddedos-daily/state.json`, `domains.items.defence` (hardware use case, pipeline stage "selected", last researched 2026-11-25).
> **Source rule:** every factual claim in this spec comes from the live datasheet, the live BOM, the live power sim, the register, or growth-backlog items D1–D14 (filed 2026-11-12 / 2026-11-25), or is labelled **PROPOSED**. Nothing else is asserted as a datasheet fact.
> Pins re-verified against a first-party read on 2026-12-08 are marked **VERIFIED**; pins carried from D1–D14 without a fresh read are marked **CARRIED**; anything that could not be verified is marked **UNVERIFIED**. Standard numbers confirmed only by convergent secondary sources are marked **SECONDARY**. This spec certifies nothing.

## 1. Product summary (datasheet)

eC4I-7000 is a deployable command-and-control (C2) fusion node — the defence
reference product. It ingests the allied tactical picture from external
terminals (JREAP-C carrying the Link-16 picture, plus VMF feeds), correlates
it on a Jetson Orin NX, and presents one common operating picture (COP).
Classified and unclassified enclaves are held apart by physically separate
guard processors so the two enclaves never share a memory controller.

| Parameter | Datasheet value |
|---|---|
| Model | eC4I-7000 — deployable C2 fusion node |
| Processor | Zynq UltraScale+ XCZU3EG + Jetson Orin NX for AI fusion |
| Tactical data links | Link-16 (MIL-STD-6016), VMF, JREAP-C |
| Track capacity | 8,000 tracks, correlated across 6 sources (TARGET — §5.4) |
| Cross-domain | Physically separate enclave processors, unidirectional guard |
| Cryptography | Suite B, hardware key store, zeroise on tamper (D1-open — §8.1) |
| Interfaces | 10GbE x4, 1GbE x8, serial x8 |
| Environment | MIL-STD-810H transit case, −32 °C to +60 °C |
| PCB | 14 layers, 260 mm x 200 mm, IPC Class 3, ENIG, conformal coated (D1-open — §8.1) |
| Security | Tamper mesh over key storage region |

## 2. Hardware inventory

The BOM is the eC4I-7000 BOM: every line falls under a datasheet category
or interface (processor, fusion accelerator, guard processors, interfaces,
enclosure connectors) — the datasheet names categories and families, not
part numbers, so BOM-only selections (exact SKUs, passives, regulators)
are BOM-sourced, not independently datasheet-verified. BOM total **$1,830.12** (approximate, per the BOM itself).

| Ref | Part | Role | Basis |
|---|---|---|---|
| U1 | AMD Xilinx XCZU3EG-1SFVC784E, FBGA784, $385.00 | Tactical data-link processor | Datasheet + BOM |
| U2 | NVIDIA Jetson Orin NX 16 GB, 900-13767-0000-000, $699.00 | AI track-fusion accelerator | Datasheet + BOM |
| U3–U4 | 2× STMicroelectronics STM32U575ZIT6Q, LQFP144, $9.10 ea | Cross-domain guard processors, separate enclave | Datasheet + BOM |
| U5–U8 | 4× Micron MT53E1G32D2FW-046, 4 GB LPDDR4X | Track and message memory | BOM |
| U9–U10 | 2× Micron MTFC64GAKAENA-4M, 64 GB eMMC | Mission data storage | BOM |
| U11–U12 | 2× NXP SE050C2HQ1/Z01SDZ | Secure element for Suite B key storage (D1-open) | BOM |
| U13 | Analog Devices MAX32520-KIT | PUF root of trust with tamper zeroise | BOM |
| U14–U21 | 8× TI DP83867IRPAPR | Gigabit Ethernet PHY (matches 1GbE x8) | BOM |
| U22–U23 | 2× Analog Devices MAX14830ETM+ | Quad UART for serial data links (matches serial x8) | BOM |
| U24–U31 | 8× Analog Devices LT8640IUDC#PBF | Point-of-load regulation | BOM |
| J1–J4 | 4× TE 2007196-1 SFP+ cage | 10GbE tactical network (matches 10GbE x4) | BOM |
| J5–J8 | 4× Amphenol D38999/26WD35SN | MIL-DTL-38999 circular connector, 37-way | BOM |
| PCB1 | 12-layer FR-4, ENIG, IPC Class 3, $48.00 | Board (D1-open: datasheet says 14 layers — §8.1) | BOM |
| C/R | 300× 100 nF, 36× 47 µF, 150× 10 kΩ | Decoupling / bulk / pull | BOM |

Notes:
- **No Link-16 terminal and no RF front end appear in the BOM.** The node
  does not receive Link-16 over the air: the waveform and terminal are
  external (D3, decided 2026-10-30). The node ingests the picture over IP
  and serial from the terminal. Do not cost or specify a terminal from this
  BOM.
- **No display, keyboard, or operator console appears in the BOM.** The COP
  is presented to an external display/client over the network; the console
  is not part of this board.
- No per-part power figure exists in the BOM; power comes from the sim (§6).

## 3. Feature list the hardware needs

Source column: D = datasheet, B = BOM, R = register use case, S = this spec
(decided §5), P2 = PROPOSED (not in any source; needs a decision before it
becomes a requirement).

| # | Feature | Source | Hardware it exercises |
|---|---|---|---|
| F1 | Ingest Link-16 J-series picture via JREAP-C over IP | D, R, S | U1, J1–J4 (10GbE) |
| F2 | Ingest VMF K-series feeds over serial / Ethernet | D, R, S | U1, U22–U23, U14–U21 |
| F3 | Correlate 8,000 tracks across 6 sources into one COP | D, R, S | U2, U5–U8 |
| F4 | Present one common operating picture to an external client | R, S | U2, J1–J4 |
| F5 | Hold classified / unclassified enclaves apart on separate guard processors | D, R, S | U3–U4 |
| F6 | Unidirectional guard between enclaves (no return path) | D, S | U3–U4 |
| F7 | Hardware key store + zeroise on tamper | D, B, S | U11–U13 |
| F8 | Tamper mesh over key-storage region | D, S | PCB1 |
| F9 | Mission-data storage (64 GB eMMC ×2) | B, S | U9–U10 |
| F10 | 10GbE ×4 + 1GbE ×8 + serial ×8 external interfaces | D, B | J1–J8, U14–U23 |
| F11 | Operate in a MIL-STD-810H transit case, −32 °C to +60 °C | D, S | Enclosure (not in BOM) |
| F12 | Mode-based power/thermal behaviour (D10 — OPEN, §8.4) | S | Power path |
| F13 | Secure update path for node firmware | P2 — no update path exists in any source | (no part selected) |

F13 is **PROPOSED** only: no update path exists in any eC4I-7000 source. It
is listed so the gap is visible — the FIPS 140-3 Level 3 target (§5.5) and
the CNSA 2.0 refresh (D1) will both require the node to answer how its
software and crypto are maintained — not as a requirement yet.

## 4. Protocols and interfaces

| Link | Protocol / shape | Source |
|---|---|---|
| Terminal ↔ node | JREAP-C over IP (UDP or TCP, unicast or multicast) into 10GbE | D, R, S (§5.3) |
| Terminal / ground station ↔ node | VMF K-series over serial (MAX14830 UARTs) or Ethernet | D, R, S (§5.3) |
| U1 ↔ U2 | Zynq ↔ Orin NX fusion path — **PROPOSED**, interconnect not named in any source | P2 |
| U1/U2 ↔ guard processors | Inter-enclave API — contract owned by D4 (eSec), **not defined here** | S, D4 |
| Guard → COP | Unidirectional only — classified-to-unclassified release through the guard, never the reverse | D, S (§5.2) |
| Node ↔ COP client | COP over 10GbE — presentation format **PROPOSED** (no format named in any source) | P2 |
| Node ↔ power | 28 V bus (sim) — input connector **not in the BOM** | Sim, S |

Constraints carried from the register and live verification (2026-12-08):
- The JREAP-C / VMF ingress contracts do not exist in eos/eNet today (D3,
  still open): no JREAP-C codec, no VMF codec, no internal track model, no
  translation point where J/K messages become tracks. This spec's §4/§5.3
  are the contracts D3 builds against. **No codec is ever written from
  public summaries** — licensed copies of MIL-STD-6016 / STANAG 5516 /
  MIL-STD-6017 / MIL-STD-3011 are the access precondition (D3).
- The EoSim C4ISR fusion-node simulation does not exist today (D5, still
  open): no track generator, no JREAP-C/VMF ingest stubs, no guard-enclave
  model. The sim exercises §5.3 feeds and §5.4 targets in sim once D3 fixes
  the contract shape.
- The cross-domain guard contract does not exist today (D4, still open):
  enclave separation rules, key-store boundary, and the FIPS 140-3 Level 3
  module question are eSec's contract to write. This spec fixes the
  hardware split (§5.2); D4 fixes what may cross it.
- No defence hop is walkable in the hardware self-check set until D2 lands
  (spec) + D5 lands (sim loop). The chain runs the node in EoSim first
  (D5), the same pattern as energy-power.

## 5. D15–D18 — decisions executed in this spec

### 5.1 D15 — Platform pin — DECIDED: Zynq UltraScale+ XCZU3EG + Jetson Orin NX 16 GB

**The platform is the Zynq UltraScale+ XCZU3EG (tactical data-link
processor) plus the Jetson Orin NX 16 GB (AI track-fusion accelerator).**

Rationale (all figures from live sources):
- Both parts are pinned in the datasheet (Zynq UltraScale+ XCZU3EG;
  Jetson Orin NX for AI fusion) and the BOM pins the exact SKUs and
  prices — XCZU3EG-1SFVC784E at $385.00 and Orin NX 16 GB
  (900-13767-0000-000) at $699.00. The family-level pin is the
  datasheet's; the exact SKUs are the BOM's alone, not a second
  independent confirmation.
- Role split is fixed by the datasheet: the Zynq owns the tactical links
  (JREAP-C / VMF ingress, §5.3); the Orin NX owns track fusion and the COP
  (§5.4). The Zynq is the deterministic front end; the Orin NX is the
  fusion compute. Neither part substitutes for the other.
- Open: the Zynq ↔ Orin NX interconnect (F-§4, PROPOSED) — no bus, link,
  or protocol is named in any source. The interconnect decision is a
  bundle-stage item, and the feed-to-fusion path in §5.3 depends on it:
  until the interconnect is specified the ingest-to-fusion path is
  incomplete, not merely an isolated open item.
- Memory follows the roles: 4× 4 GB LPDDR4X is track/message memory for the
  fusion load; 2× 64 GB eMMC is mission-data storage. Which memory hangs
  off which processor is **UNVERIFIED** — the BOM does not say, and this
  spec does not guess.

### 5.2 D16 — Guard-processor enclave split — DECIDED: two STM32U575, one per enclave, no shared memory controller

**Two STM32U575ZIT6Q guard processors, one per enclave (classified /
unclassified), physically separate, with no shared memory controller and a
unidirectional guard between them.**

Rationale (all figures from live sources):
- The BOM lists exactly two STM32U575 (U3–U4, $9.10 each), described as
  "Cross-domain guard processor, separate enclave". The datasheet's
  overview states the enclaves "never share a memory controller" and the
  spec table states "physically separate enclave processors, unidirectional
  guard". Two processors, two enclaves: the mapping is one-to-one.
- The guard is unidirectional: release flows classified → unclassified
  through the guard; there is no return path, and no enclave talks to the
  other except through its guard processor. This is a hardware rule, not a
  software policy — it holds even if the fusion software is compromised,
  because the guard processors are separate hardware from the fusion
  processors. The physically-enforced one-way interface between the two
  guard processors (directional hardware, not firmware policy) is itself
  an open bundle-stage item (§8.10): this spec decides the split, not the
  link hardware that enforces it.
- What may cross the guard — message types, release rules, the key-store
  boundary — is **NOT decided here**: that is the D4 guard contract
  (eSec), which also answers the FIPS 140-3 Level 3 module question (§5.5).
  This spec fixes the hardware split; D4 fixes the crossing rules.
- The guard processors are STM32U575 Cortex-M33 parts — the same
  constrained-MCU class as the eCS-200 / eEnvStation lineage. Reusing the
  class keeps one guard-processor target across the org; D4 contracts
  against the *capability* the part provides (an isolated MCU with no
  shared memory controller, its own key-store boundary, and a
  unidirectional release path), with STM32U575 recorded as the first
  conforming implementation — not against the part number itself, so a
  later guard processor does not require re-cutting the contract.
  ("Cortex-M33" is **SECONDARY** — the core is not named in the
  datasheet, BOM, or sim. The eEnvStation lineage is the environmental
  monitoring station named in
  `eSmartCity_CAD_Design/urban_infrastructure/product_datasheet.md:11`;
  no eEnvStation spec exists to cite.)
- **Fail-closed (decided §5.6):** a guard-processor fault, a tamper event,
  or a loss of either enclave halts release in that direction. No
  fail-open path exists.

### 5.3 D17 — Feed contracts — DECIDED: JREAP-C (Link-16 picture) + VMF over IP/serial from external terminals

**Feed 1: JREAP-C over IP from an external Link-16 terminal. Feed 2: VMF
K-series over serial or Ethernet from external terminals / ground
stations. The waveform and the terminal are OUT of EoS scope.**

Rationale:
- JREAP-C is Appendix C of MIL-STD-3011 (NATO STANAG 5518): Link-16
  J-series messages encapsulated over IP (UDP or TCP, unicast or
  multicast). **SECONDARY** (convergent secondary sources, 2026-12-08):
  the standard numbers and the Appendix C / IP mapping are confirmed by
  multiple independent secondary reads; no first-party DoD copy was read,
  and no revision/edition is cited — the revision is **UNVERIFIED** until a
  licensed copy is in hand (D3 access precondition).
- VMF is MIL-STD-6017: K-series messages, with the application header in
  MIL-STD-2045-47001 and the combat-net-radio bearer in MIL-STD-188-220.
  **SECONDARY** (same basis as JREAP-C above): numbers and the three-document
  control set converge across secondary reads; no revision cited, no
  first-party copy read. VMF over IP carries a 2045-47001 header + K-series
  message in one packet (secondary); the multicast default address/port is
  **UNVERIFIED** and is not repeated here.
- Link-16 itself is MIL-STD-6016 (NATO STANAG 5516) per the datasheet —
  **CARRIED** as a datasheet pin. The J-series message catalogue (which
  J-messages the node must decode) is **OPEN**: no message list exists in
  any source, and the list is D3's to settle once licensed copies arrive.
- **The six sources are NOT named in any source.** The datasheet and the
  register both say "6 sources" without naming them. Naming the six
  sources — which terminals, which feeds, which are JREAP-C vs VMF — is an
  open D3 decision (§8.2). Do not assert a source list until D3 names it.
- Ingress translation point (decided): J/K messages become internal tracks
  at the Zynq (U1). The Orin NX never sees raw J/K messages — it sees the
  internal track model. The internal track model itself is D3's contract to
  define; this spec fixes only where translation happens.
- Feed authentication and integrity (open, D3): the feed contracts above
  name transports, not trust — nothing here requires a feed to prove its
  peer or its integrity, so an implementation following this spec alone
  could ingest a forged or modified J/K message as a track. D3 must add
  the peer-authentication and integrity requirement (mechanism and key
  management) before any feed is trusted; until then no feed is a trusted
  source.
- MCP surface: the unclassified COP interrogation surface may be wrapped as
  MCP tools later, under eSec Controls 7–9 — and **NEVER the classified
  enclave** (D2). No MCP surface is specified here.

### 5.4 D18 — Correlation targets — TARGETS, NOT CLAIMS: 8,000 tracks / 6 sources

**Target: 8,000 tracks correlated across 6 sources into one common
operating picture.**

Rationale and honest scope limit:
- The figures are the datasheet's and the register's: "8000 tracks,
  correlated across 6 sources" (datasheet) and "8,000 tracks / 6 sources
  correlated on Jetson Orin NX" (register). The target is what the fusion
  load model is budgeted against; **no throughput, latency, or
  update-rate figure is claimed** — none exists in any source.
- What the target means: at the target load the node holds 8,000 tracks in
  memory (4× 4 GB LPDDR4X is the track/message memory, §5.1), each track
  carrying contributions from up to 6 sources, and presents one COP. A
  track that loses all sources ages out per the safe state (§5.6); it is
  never held as current on stale data.
- What the target does NOT mean: it is not a measured benchmark, not a
  guarantee the Orin NX sustains it, and not a claim about any single
  source's rate. The fusion load model — per-track cost, per-source cost,
  the rate at which the 8,000-track budget is consumed — is D2's Specify
  scope and is **OPEN** until D5's sim measures it. A node that sustains
  fewer tracks at the target latency is still a result — the spec does not
  pre-decide the outcome.
- The six sources are unnamed (§5.3, §8.2): the "6" is a count target, not
  a source list.

### 5.5 Standards pin — PINNED (datasheet pins carried; revisions UNVERIFIED unless noted)

| Standard | Pin | Basis |
|---|---|---|
| MIL-STD-6016 — Link-16 / TADIL-J message standard | **Pinned** (datasheet) | **CARRIED** from the datasheet (compliance table). No revision cited — **UNVERIFIED** until a licensed copy is in hand (D3). |
| STANAG 5516 — NATO tactical data exchange (Link-16) | **Pinned** (datasheet) | **CARRIED** from the datasheet (compliance table). No edition cited — **UNVERIFIED**. |
| MIL-STD-3011 App. C / STANAG 5518 — JREAP-C over IP | **Pinned** (feed contract) | **SECONDARY** (convergent, 2026-12-08); revision **UNVERIFIED** (§5.3). |
| MIL-STD-6017 — VMF, K-series messages | **Pinned** (feed contract) | **SECONDARY** (convergent, 2026-12-08); revision **UNVERIFIED** (§5.3). |
| MIL-STD-2045-47001 — VMF application header | **Pinned** (feed contract) | **SECONDARY** (convergent, 2026-12-08); revision **UNVERIFIED**. |
| MIL-STD-188-220 — combat-net-radio bearer for VMF | **Pinned** (bearer, CNR only) | **SECONDARY** (convergent, 2026-12-08); revision **UNVERIFIED**. VMF over IP does not use it. |
| FIPS 140-3 Level 3 — cryptographic module security | **TARGET, NOT CLAIMED** (datasheet compliance table) | **CARRIED** as a datasheet target. No module is identified, no certificate exists — the module question is D4's. Do not claim certification. |
| MIL-STD-810H — environmental (transit case, −32 °C to +60 °C) | **Pinned** (datasheet) | **CARRIED** from the datasheet. No test evidence exists — the range is a design target, not a qualification result. |
| MIL-DTL-38999 — circular connectors (J5–J8) | **Pinned** (BOM) | **CARRIED** from the BOM (D38999/26WD35SN). Series III per BOM. |
| CNSA 2.0 / Suite B | **NOT PINNED — D1-open** | Datasheet + BOM both still say "Suite B" (retired 2018). D1 owns the CNSA 2.0 refresh; this spec does not re-pin crypto (§8.1). |

Caveat (honest): MIL-STD-6016, MIL-STD-6017, MIL-STD-3011, and
MIL-STD-2045-47001 are distribution-controlled documents (VMF is
distribution class C). No revision number, message catalogue, or field
definition is cited in this spec from a public summary — the D3 access
precondition (licensed copies in hand) gates all codec work. The pins above
name the standards; they do not reproduce them.

### 5.6 Safe state — DECIDED: fail-closed tracks, fail-closed guard, zeroise on tamper

**The safe state is decided as follows (the register's proposed state,
decided here — CARRIED from the register, whose fields are quoted in the
header; the register itself lives outside this repo):**
- A track is **stale** when no source has updated it within **2× the
  configured source update interval (PROPOSED threshold — D3 confirms the
  interval)**. A stale track is flagged stale on the COP and ages out; it
  is never presented as current.
- **Never synthesize tracks.** A missing, faulty, or stale source produces
  no track — no interpolation, no model fill, no cross-source substitution.
  A source that goes silent contributes nothing until it reports again.
- **Never clear a track on stale data.** A stale report — data that arrives
  already out of date, or the absence of data — never deletes a track. A
  track is removed only by fresh data reporting it gone, or by the age-out
  timer (2× the source update interval with no update), which is time
  expiry, not a decision taken on stale data. The track stays on the COP,
  flagged stale, until one of those two removes it.
- On guard-processor fault, tamper event, or loss of either enclave: the
  guard halts release in that direction (fail-closed). The COP shows the
  last releasable picture flagged as held — never as live.
- On tamper: zeroise the key store (MAX32520 PUF root of trust + SE050
  secure elements) per the datasheet. Zeroise is a hardware action, not a
  software flag. The tamper-to-SE050 erase path — how each element's keys
  are erased, not only the PUF root's — is a bundle-stage requirement:
  the requirement covers both elements; the mechanism is not specified
  here.

### 5.7 Power/thermal frame — FRAME STATED, NOT CLOSED

Known quantities (from the live power sim):
- Single operating point: **54.0 W total** (Zynq 14.5 W, Orin NX 25.0 W,
  guards 0.8 W, LPDDR4 4.4 W, eMMC 0.6 W, PHYs 3.6 W, SFP+ 4.0 W,
  security/housekeeping 1.1 W); 28 V bus → 1,929 mA load current;
  **62.07 W input** at 87% DC-DC efficiency, i.e. 2,217 mA at the bus
  input. The sim's bus-current line is the load-side current (54 W /
  28 V); a supply sized from 1,929 mA would be undersized — size the
  input feed from 2,217 mA. These are sim outputs, not measurements.

Missing inputs — the budget cannot close until these exist:
- **Mode table (D10):** the sim has one operating point. Fusion load
  scales with track count, the Orin NX has a 25 W peak vs a lower floor,
  and guard + security housekeeping vary per mode. No per-mode figure
  exists.
- **Thermal check:** no thermal model exists against the −32 °C to +60 °C
  transit case. The 54.0 W point has not been checked against the case.

**No deployability claim is stated in this spec.** Any claim the node
deploys in its transit case before the mode table + thermal check exist
would be invented.

## 6. Power budget (sim outputs, not measurements)

| Quantity | Value | Source |
|---|---|---|
| Total load, single operating point | 54.0 W | Power sim (live read 2026-12-08) |
| Bus load current | 28 V → 1,929 mA (54.0 W load) | Power sim |
| Bus input current | 28 V → 2,217 mA (62.07 W input) | Derived: 62.07 W / 28 V — size the input feed from this, not the load current |
| Input power at 87% DC-DC efficiency | 62.07 W | Power sim |
| Zynq UltraScale+ data-link processor | 14.5 W | Power sim |
| Jetson Orin NX AI fusion | 25.0 W | Power sim |
| Cross-domain guard processors (×2) | 0.8 W | Power sim |
| LPDDR4 ×4 / eMMC ×2 | 4.4 W / 0.6 W | Power sim |
| GbE PHY ×8 / SFP+ ×4 | 3.6 W / 4.0 W | Power sim |
| Security and housekeeping | 1.1 W | Power sim |
| Mode table | **Unknown** | — (gap 4) |
| Thermal check vs −32 °C to +60 °C | **Unknown** | — (gap 4) |

No power figure in this spec overrides any datasheet claim, because the
datasheet makes no power claim. The sim is what D10 expands into a mode
table; §5.7 is the acceptance test for closing it.

## 7. Correlation budget (targets, not measurements)

| Quantity | Value | Source |
|---|---|---|
| Tracks held | 8,000 (TARGET) | Datasheet + register |
| Sources correlated | 6 (TARGET — unnamed, §5.3) | Datasheet + register |
| Track memory | 4× 4 GB LPDDR4X | BOM |
| Per-track cost / per-source cost | **Unknown** | — (gap 5) |
| Fusion latency / update rate | **Unknown** | — (no source) |
| Source update interval (staleness threshold) | **Undecided (D3)** | — (gap 5) |

The 8,000-track / 6-source figures are the load the fusion design is
budgeted against. They are not benchmarks. D5's sim measures the load model;
until then, no performance figure is claimed.

## 8. Open decisions and gaps

1. **D1 (compliance baseline refresh)** — open; the datasheet still says
   "Suite B" (retired 2018) and "14 layers" against the BOM's 12-layer
   PCB; the BOM's SE050 line still reads "Suite B key storage". D1 owns
   the CNSA 2.0 refresh and the layer-count resolution. This spec records
   both values and picks neither. Also D1-open: `bom.csv:8` (U13) gives
   the MPN as `MAX32520-KIT` against a `MAX32520` value and `TQFN`
   footprint — the row disagrees with itself about whether U13 is an
   evaluation kit or a placeable chip, and the placeable MPN must be
   confirmed before layout. Pre-existing in the BOM, not introduced by
   this spec.
2. **D3 (tactical-link ingress decision)** — open; the six sources are
   unnamed, the J-message catalogue is unsettled, the internal track model
   is undefined, the feed authentication/integrity requirement (§5.3) is
   unsettled, and no licensed MIL-STD copy is in hand. This spec's §4
   and §5.3 are the contracts D3 builds against.
3. **D4 (cross-domain guard contract, eSec)** — open; enclave separation
   rules, key-store boundary, and the FIPS 140-3 Level 3 module question
   are unwritten. This spec fixes the hardware split (§5.2); D4 fixes what
   may cross it. D12 notes the guard contract builds on merged eos #244
   (envelope capabilities enforced) — the inter-enclave API's
   capability-scoping mechanism exists on master.
4. **D10 (mode-based power/thermal table)** — open; the sim has a single
   54.0 W operating point and no thermal check against the transit case.
5. **Fusion load model (§7):** per-track / per-source cost, source update
   interval, latency — unmeasured until D5's sim exists. The 8,000-track
   target is a budget, not a benchmark.
6. **D5 (EoSim C4ISR fusion-node simulation)** — open; no track generator,
   no JREAP-C/VMF ingest stubs, no guard-enclave model. Depends on the D3
   contract shape this spec enables.
7. **D6 (MOSA alignment decision)** — open; SOSA / CMOSS / VICTORY
   applicability and the form-factor verdict are undecided. D8 anchors the
   decision in Army Directive 2026-21 (first-party, effective Aug 24,
   2026); D11 adds the DoW MOSA memo of Sept 21, 2026, the NGC2
   "ready to scale" position, and the common-data-layer baseline (SOSA
   Snapshot 3 expired); D14 notes the implementing guidance was ~3 days
   overdue as of Nov 25, 2026, with the directive's §4d naming tracks and
   feeds. The MOSA verdict gates procurement adoption, not this spec.
8. **D7 (CMMC posture note)** — carried: CMMC Phase 2 transition suspended
   July 13, 2026, Phase 1 stands, pending the 60-day Reform Task Force
   review (Class Deviation 2026-O0025 Rev 3). Recorded here; the posture
   note itself is not this spec's to write.
9. **D9 / D13 (crypto refresh inputs)** — carried: CNSA 2.0 FAQ v2.2
   (October 2026 update), CNSSP 15 dates (gate Jan 1, 2027; phase-out of
   non-supporting equipment Dec 31, 2030; CNSA 2.0 mandatory Dec 31,
   2031), EO 14412, CSfC 2026 updates; NIST IR 8547 final (October 2026 —
   deprecates quantum-vulnerable public-key algorithms after 2030,
   disallows after 2035); NSPM-12 (June 12, 2026). These feed D1/D4, not
   this spec.
10. **Zynq ↔ Orin NX interconnect (§5.1)** — unnamed in every source;
    decide at bundle stage. The guard-processor-to-guard-processor
    physical link (§5.2) is likewise open: the directional hardware
    enforcing one-way release is a bundle-stage decision, not specified
    here.
11. **Memory attachment (§5.1)** — which memory hangs off which processor
    is UNVERIFIED; confirm against the schematic before layout.
12. **COP presentation format (§4)** — no format named in any source;
    PROPOSED at bundle stage.
13. **F13 update path** — no update path exists in any source; needed
    before the FIPS 140-3 target or the CNSA 2.0 refresh can be exercised
    on the node.
14. **BOM gaps:** no power input connector, no enclosure, no terminal, no
    console — the BOM covers the board, not the deployable system. A
    system-level BOM (enclosure, power input, terminal interface) must be
    created at bundle stage; no system cost figure is claimed in this spec.
15. **D2 remainder — bundle stage:** this spec completes the Specify
    slice; the Build slice (board, firmware, sim) follows D3/D4/D5.

## 9. Traceability

- Growth backlog **D1** (compliance baseline refresh, size S, home eCAD +
  www) — **open**; the Suite B and 14-vs-12-layer discrepancies are
  recorded in §8.1 and in this spec's §1/§2/§5.5 without being resolved.
  D9/D13 refresh the citation to FAQ v2.2 + EO 14412 + NIST IR 8547 final.
- Growth backlog **D2** (eC4I-7000 Specify-stage spec, size M, home
  eCAD-Hardware-Products) — **this spec IS the D2 deliverable.** Seam 4.
  Seam + journey stage: Stage 1 (choosing hardware — platform, guard
  split, feed contracts, correlation targets fixed in writing) + Stage 6
  (integrating/shipping — the allied picture must ingest or the node
  cannot ship) + Stage 4 (building — D3/D5 have no contract to build
  against until the spec exists).
- Growth backlog **D3** (tactical-link ingress decision, size S, home eos +
  eNet) — **open**; §5.3 is the contract it builds against; the six-source
  naming, the J-message catalogue, and the licensed-copy precondition are
  its to settle.
- Growth backlog **D4** (cross-domain guard contract, size M, home eSec) —
  **open**; §5.2 is the hardware split it contracts against; D12 (eos #244
  merged) gives it the capability-scoping mechanism.
- Growth backlog **D5** (EoSim fusion-node simulation, size M, home EoSim)
  — **open**; depends on the D3 contract shape this spec enables.
- Growth backlog **D6** (MOSA alignment decision, size S) — **open**; D8
  (Army Directive 2026-21), D11 (DoW MOSA memo + NGC2 + common data
  layer), and D14 (implementing-guidance watch) are its evidence inputs.
- Growth backlog **D7** (CMMC posture note) — **carried** in §8.8; the
  posture note itself is not this spec's deliverable.
- Growth backlog **D10** (mode-based power/thermal table, size S, home
  eCAD) — **open**; §5.7/§6 are the single operating point it expands.
- Growth backlog **D11–D14** — **carried** as evidence inputs (§8.7,
  §8.9, §9): D11 MOSA evidence update, D12 guard-contract follow-on,
  D13 crypto refresh, D14 implementing-guidance watch.
- Queue items **D15–D18** (Specify slice: platform pin, guard split, feed
  contracts, correlation targets) — **executed in §5 of this spec.**
- Pipeline stage after this step: defence moves selected →
  **specified** (register update is the loop's bookkeeping, not this PR).

---

*Signature: av_mando*
