# TinyML Platforms — Product Datasheet
> **Revision:** v1.1 | **Date:** 2026-12-05 | **Status:** Design Phase
> v1.1 (EA3): compliance edition pins, EN 300 328 scope for the BLE 5.4 radio, BOM-vs-sim reconciliation. No specification values changed.

## Product Overview
Battery-powered TinyML sensor node running quantised models entirely on a Cortex-M33, with no external accelerator. The design target is a year of always-on keyword and anomaly detection from a single coin cell, which constrains the model budget to roughly 256KB and 2 MFLOPs per inference.

## Electrical Specifications — eTML-100
| Parameter | Specification |
|---|---|
| **Processor** | STM32U575 Cortex-M33 at 160MHz with TrustZone |
| **Model budget** | 256KB quantised INT8, ~2 MFLOPs per inference |
| **Inference rate** | 10Hz always-on, 1.8ms per keyword inference |
| **Sensing** | IMU, microphone, temperature, humidity and pressure |
| **Wake power** | 3.2uA in always-on listening with hardware VAD |
| **Connectivity** | BLE 5.4 for model update and event reporting |
| **Battery life** | 12 months on a single CR2032 at 10Hz duty |

## PCB Specifications
| Parameter | Value |
|---|---|
| **Layers** | 6 |
| **Dimensions** | 48mm x 36mm |
| **IPC Class** | Class 2 |
| **Finish** | ENIG |
| **Constraint** | No component above 1.2mm for wearable enclosure |

## Compliance Targets
| Standard | Edition | Scope |
|---|---|---|
| FCC Part 15 Subpart B | — | Unintentional radiator emissions |
| EN 300 328 | ETSI EN 300 328 V2.2.2 (2019-07) | 2.4 GHz wideband transmission systems — the nRF52840 BLE 5.4 radio (2.400–2.4835 GHz); harmonised standard for presumption of conformity with RED Article 3(2). V2.2.2 is the only version cited in the Official Journal (V2.1.1 withdrawn 6 August 2021). |
| IEC 62368-1 | IEC 62368-1:2023, Ed. 4.0 | Equipment safety (audio/video, information and communication technology equipment) |

### Division targets — pinned, not applicable to eTML-100
The eEdgeAI catalog pins these two targets at division level for sibling products. They are recorded here with their editions so the catalog pin is traceable, but neither applies to eTML-100 as specified:

| Standard | Edition | Applicability |
|---|---|---|
| IEC 62471 | IEC 62471:2006, Ed. 1.0 (base edition; IEC 62471-7:2023 covers light sources and luminaires primarily emitting visible radiation) | Not applicable to eTML-100: the node has no optical emitter — no LED or lamp in the BOM. The catalog target belongs to eVIS-600 (850 nm IR strobe, Risk Group 1). If an optical emitter is added, assess against IEC 62471:2006. Note: IEC 62471:2006 carries a 2026 stability date and a dual-logo replacement is in work. |
| ISO 26262 | ISO 26262:2018, 2nd edition, 12 parts, ASIL-B target | Not applicable to eTML-100: the node is a general-purpose TinyML sensor node, not an automotive safety item. The catalog target belongs to eSFU-500 (automotive sensor fusion, ASIL-B). Note: a 3rd edition is at Draft International Standard ballot (opened 14 October 2026); no publication date is set, and ISO 26262:2018 remains the edition to work to until it publishes. |

## Regulatory outlook — Cyber Resilience Act and AI Act
| Regime | Date | What it means for eTML-100 |
|---|---|---|
| Cyber Resilience Act (Regulation (EU) 2024/2847) | Main obligations apply 11 December 2027 | The node is a product with digital elements. Model and firmware updates delivered over the BLE radio are security updates: the update path must be signed and verified before load. The BOM already carries the anchor for this — OPTIGA Trust M (U8) for signed model verification — and the signed-model load path is the EA2 contract (eAI), not this datasheet. |
| EU AI Act, as amended by the Digital Omnibus on AI (Regulation (EU) 2026/1744, in force 27 July 2026) | High-risk obligations apply 2 December 2027 (Annex III stand-alone systems) and 2 August 2028 (Annex I, high-risk AI embedded in products) | eTML-100's keyword/anomaly models are not classified high-risk today; the dates are recorded so a future classification change (e.g. a safety-component use) has a known clock. No conformity claim is made here. |

## BOM and simulation reconciliation
Reconciled 2026-12-05 against `bom.csv` (blob `fefe6cae`) and `simulation/power_budget_sim.py` (blob `843ee39d`). EoSim has no eTML-100 model yet (EA1, the keyword-spotting harness, has not landed), so the in-repo power sim is the only simulation leg.

| Item | Datasheet | BOM / sim | Status |
|---|---|---|---|
| BOM total | $38.15 | `bom.csv` line items sum to $38.15 (13 lines, largest: 6-layer PCB $11.00, STM32U575 $8.40, nRF52840 $4.90) | Reconciled — matches |
| Battery life | 12 months on one CR2032 at 10 Hz duty | `power_budget_sim.py` predicts 792 h (33.0 days, 0.09 years) at 0.284 mA average — the inference burst (8.9 mA at 3% duty) dominates the average, not the 3.2 uA always-on figure | OPEN — the 12-month headline is inconsistent with the sim by ~11x. Not changed in this revision: the headline is a design target, and the duty-cycle model is unmeasured until EA1's harness exists. Resolve by measuring the real inference duty cycle or correcting the headline once EA1 lands. |
| Always-on bound | 3.2 uA always-on listening | At 3.2 uA alone, 225 mAh gives ~70,300 h (~8.0 years) — the 12-month headline matches neither the always-on-only bound nor the duty-cycled sim | OPEN — same item as above; the headline sits between the two bounds and matches neither model |
| Radio | BLE 5.4 (nRF52840) | BOM U2 is NRF52840-QIAA-R; sim models BLE event report (6.2 mA, 0.18% duty) and model update over BLE (15 mA, 0.02% duty) | Reconciled — matches |
| Model storage | 256 KB INT8 | BOM U5 is a 4 MB QSPI flash (W25Q32JVSSIQ) for model and firmware storage; no EoSim model exists to check the 256 KB budget against | Open, tracked by EA1/EA2 — the budget is a design target, not a measured figure |

## Open items
| # | Item | Owner |
|---|---|---|
| 1 | Battery-life headline (12 months) vs sim (33 days) — see reconciliation table above | EA1 (harness gives a measured duty cycle) |
| 2 | Datasheet omits EN 55032 Class B, which the catalog lists for eTML-100 (multimedia equipment emissions) — edition not yet verified, left for a follow-up refresh | Next datasheet refresh |
| 3 | IEC 62471 / ISO 26262 applicability to be re-checked if the node gains an optical emitter or an automotive use case | Specify stage |
