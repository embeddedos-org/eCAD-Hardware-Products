# TinyML Platforms — Product Datasheet
> **Revision:** v1.1 | **Date:** 2026-12-05 | **Status:** Design Phase

## Product Overview
Battery-powered TinyML sensor node running quantised models entirely on a Cortex-M33, with no external accelerator. The design target is a year of always-on keyword and anomaly detection from a single coin cell, which constrains the model budget to roughly 256KB and 2 MFLOPs per inference. Open item (EA3, 2026-12-05): the 12-month battery headline is unreconciled with simulation/power_budget_sim.py, which predicts 33 days at 0.284 mA average — the inference burst dominates, not the 3.2 uA always-on figure. The headline stands as a design target until the EA1 harness measures the real inference duty cycle; see the PR body for the full BOM-vs-sim reconciliation.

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
| Standard | Scope |
|---|---|
| FCC Part 15 Subpart B | Unintentional radiator emissions |
| EN 300 328 V2.2.2 (2019-07) | 2.4 GHz wideband transmission systems — the nRF52840 BLE 5.4 radio (2.400-2.4835 GHz); harmonised standard for presumption of conformity with RED Article 3(2); the only version cited in the Official Journal (V2.1.1 withdrawn 6 August 2021) |
| IEC 62368-1:2023 Ed. 4.0 | Equipment safety (audio/video, information and communication technology equipment) |
| IEC 62471:2006 Ed. 1.0 | Not applicable to eTML-100 — no optical emitter in the BOM; catalog target belongs to eVIS-600 (850 nm IR strobe, Risk Group 1). Re-check if an optical emitter is added. (IEC 62471-7:2023 covers light sources and luminaires primarily emitting visible radiation.) |
| ISO 26262:2018 (2nd edition, 12 parts, ASIL-B) | Not applicable to eTML-100 — general-purpose TinyML node, not an automotive safety item; catalog target belongs to eSFU-500. 3rd edition at DIS ballot since 14 October 2026; 2018 remains the edition to work to. |
| Cyber Resilience Act (EU) 2024/2847 | Main obligations apply 11 December 2027; BLE model/firmware update is a security update — signed and verified before load (OPTIGA Trust M anchor; signed load is the EA2 contract in eAI) |
| EU AI Act, as amended by the Digital Omnibus (EU) 2026/1744 | High-risk obligations apply 2 December 2027 (Annex III) and 2 August 2028 (Annex I); eTML-100 models are not classified high-risk today — no conformity claim made here |
