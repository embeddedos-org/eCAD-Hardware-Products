# 🌾 eFarm — Concept Datasheet

> **Status:** Concept — Specify stage 2026-12-02 (topology, gateway, region,
> SCD41 variant and safe state decided in `efarm-spec.md`; standards pinned below)
> **Category:** Climate, Food, Water
> **EmbeddedOS components:** eos (low-power kernel), eAI (crop-stress + drought prediction), AG1 LoRaWAN backend (eos/net + eNet contract + eSec keys)

## Tagline

Solar-powered LoRaWAN soil/crop sensor mesh for smallholder farmers.

## Why this exists (donor pitch)

Half a billion smallholder farmers feed a third of the world. They lose 20–40 % of yield to drought, disease, and timing decisions made without data. eFarm puts a $40 sensor under each acre and sends crop-stress and irrigation alerts to a phone via LoRaWAN — no cell tower required.

## Target users

Smallholder farmers in Sub-Saharan Africa, South Asia, Andean / Latin America; agronomy NGOs.

## Suggested donor tier

$1 K — equip a 25-acre cooperative farm.

## Hardware sketch

- STM32WL55 (built-in LoRa SX126x, ultra-low-power Cortex-M4)
- Capacitive soil moisture + EC sensor (waterproof, IP68)
- SHT41 air T/RH; BH1750 light; SCD41 NDIR CO₂
- E-paper 2.13" status display (low duty cycle)
- 0.5 W solar panel + 18650 LiFePO4 cell + TI BQ24074 charger
- IP67 enclosure with M12 sensor stub
- Gateway: RAK7268V2 LoRaWAN concentrator (primary gateway peer, decided in `efarm-spec.md` §5.2; eIoT-GW is the named alternative)

## EmbeddedOS stack

- eos (low-power kernel)
- eAI (crop-stress + drought prediction)
- AG1 LoRaWAN backend (eos/net + eNet contract + eSec key provisioning) — this
  replaces the previous "eIPC (LoRa mesh transport)" line, which was wrong:
  eIPC carries no LoRa transport. The network topology is LoRaWAN Class A star
  + TR016 Relay, not mesh (see `efarm-spec.md` §5.1).

## BOM target

$39.10 base node / $65.10 CO₂ variant at qty 1 (recomputed 2026-12-02 from
`bom.csv`; the SCD41 CO₂ sensor is an optional variant — see `efarm-spec.md`
§5.4) + shared $120 gateway. The $1K donor tier does not hold at qty-1 pricing
(25 base nodes + gateway = $1,097.50); see `efarm-spec.md` §5.4.

> Full BOM lives at [`bom.csv`](bom.csv). Schematics will be
> added under `kicad/` when the design graduates from concept to draft.

## Standards pin (AG2, 2026-12-02)

| Standard | Pin |
|---|---|
| ISO 11783-3:2026 Ed. 5 (2026-03) | Pinned (carried from AG5, 2026-11-19) |
| ISO/FDIS 11783-2 | Watch (unverified — not re-read 2026-12-02) |
| ISO 25119-1/-2/-3/-4 WDs (2026-02-06) | Pinned (carried from AG5, 2026-11-19) |
| ISO/FDIS 24882 (product cybersecurity) | Pinned — stage 50.00, FDIS registered 2026-10-22 (verified 2026-12-02, committee.iso.org); design to the FDIS text; becomes the node's cybersecurity pin when published |
| EN 50742 (protection against corruption) | Watch only, NOT pinned — publication 19 Nov 2026 unverified first-party |
| ETSI EN 303 645 V3.1.3 | Pinned (baseline until 24882 publishes) |
| LoRaWAN L2 1.0.4 / RP002-1.0.5 | Pinned (carried from AG5, 2026-11-19) |
| Regulation (EU) 2023/1230 | Applies 20 Jan 2027 (verified 2026-12-02); zero harmonised standards cited as of early Nov 2026 — re-check before bundle |
| FSMA 204 (food traceability) | Design pattern for gateway/cloud records (24-hour record production), not a compliance claim — see `efarm-spec.md` §7 |

Safe state (decided 2026-12-02, see `efarm-spec.md` §5.6): flag readings
stale/invalid + stop alerting on sensor fault, battery-low, or link loss;
**never recommend irrigation on stale data.**

## Status

This page is a **concept-stage placeholder**. It exists so that donors,
contributors, and curators can browse the design as a real GitHub URL
before any silicon is committed.

To take this design to draft:

1. Open an issue on
   [embeddedos-org/eCAD-Hardware-Products](https://github.com/embeddedos-org/eCAD-Hardware-Products/issues/new)
   titled `[future_designs/eFarm] graduate to draft`.
2. Stand up `kicad/efarm_schematic.kicad_sch` and start filling in
   the BOM at [`bom.csv`](bom.csv).
3. Cross-reference the eFab manifest if a curated stack profile makes
   sense (e.g. `eai-edge` for designs that lean on ENI + EIPC + eAI).

See the org-wide guide at
[`embeddedos-org/.github/CONTRIBUTING.md`](https://github.com/embeddedos-org/.github/blob/main/CONTRIBUTING.md).
