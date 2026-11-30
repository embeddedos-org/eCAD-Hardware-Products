# UAV & Drone Systems — Product Datasheet
> **Revision:** v1.0 | **Date:** 2026-06-03 | **Status:** Design Phase

## Product Overview
Full family of UAV platforms: fixed-wing long-endurance ISR drones, multirotor inspection drones, VTOL cargo drones, and swarm coordination modules — all running eOS AeroOS.

## Product Family

| Model | Type | Payload | Endurance | Range |
|---|---|---|---|---|
| eFW-1000 | Fixed-wing ISR | 2kg | 8h | 200km |
| eMR-400 | Multirotor inspection | 1kg | 45min | 10km |
| eVT-5000 | VTOL cargo | 5kg | 2h | 50km |
| eGCS-100 | Ground Control Station | — | — | 200km |
| eSwarm-10 | Swarm coordinator | — | — | 5km mesh |

## Electrical Specifications — eFW-1000 Flight Controller
| Parameter | Specification |
|---|---|
| **MCU** | Rockchip RK3588S + STM32H7B3 (dual) |
| **Navigation** | u-blox ZED-F9P RTK GPS (dual) + Epson G362P IMU |
| **Comms** | 900MHz LoRa + 5.8GHz video + 4G LTE backup |
| **Vision** | Sony IMX678 4K × 3 cameras |
| **LiDAR** | Livox Mid-360 solid-state |
| **Power** | 4S–6S LiPo (14.8V–22.2V) |
| **DO-178C** | Level C (commercial UAV) |

## PCB Specifications
| Parameter | Value |
|---|---|
| **Layers** | 8 |
| **Dimensions** | 100mm × 70mm |
| **IPC Class** | Class 3 |
| **Surface finish** | ENIG |

## Regulatory Path — United States (status read 2026-11-30)

The range figures in the Product Family table are design targets for the airframe and the radio link. They are not a statement that the aircraft may be flown that far: every figure above the distance a pilot can see the aircraft is a beyond-visual-line-of-sight (BVLOS) figure, and this design makes **no BVLOS compliance claim**.

| Topic | Where it stands | Source |
|---|---|---|
| Rule in force for small UAS | 14 CFR Part 107: aircraft under 55 lb at takeoff (§107.3), the aircraft kept in sight for the whole flight (§107.31), no higher than 400 ft above ground level except near a structure (§107.51(b)). | eCFR, text current to 2026-10-23 |
| Remote ID | 14 CFR Part 89 applies to operation in US airspace (§89.105). | eCFR, text current to 2026-10-22 |
| BVLOS rule | 14 CFR Part 108 is **proposed, not in force** as far as was read: notice of proposed rulemaking 90 FR 38212 (2025-08-07), Docket FAA-2025-1908. No Part 108 appears in the eCFR text above, and no final rule was found in the Federal Register on pages dated up to 2026-11-24; 2026-11-25 to 2026-11-30 was not covered. An FAA Privacy Act notice (91 FR 69305, 2026-11-03) describes the final rule as issued but gives no publication or effective date. Check the Federal Register before relying on this row. | Federal Register; eCFR |
| What the proposal would ask of the aircraft | 400 ft AGL ceiling (proposed §108.175); at most 1,320 lb combined total weight, including anything attached or carried, as a design limit for airworthiness acceptance (§108.805) — the proposal sets lower limits, 55 lb or 110 lb, for several kinds of operation; standard Remote ID under Part 89 (§108.200); the capability to avoid other aircraft (§108.825); an airworthiness acceptance for which the **manufacturer** submits a declaration of compliance (§108.105, §108.715). | NPRM, 90 FR 38367–38383 |

What this design does not have today, read against the above (`bom.csv`, this datasheet):

- **Takeoff weight.** The table gives payload only. Neither the 55 lb Part 107 limit nor any proposed Part 108 weight threshold can be checked without it.
- **Remote ID.** No Remote ID function is specified and no part for one is in the BOM. (U9 is a C-V2X transceiver: not Remote ID and not the video link.)
- **Detect and avoid.** The cameras and LiDAR are listed as sensors; no detect-and-avoid function, ADS-B receiver or performance figure is specified.
- **5.8 GHz video link.** Listed under Comms; no part for it is in the BOM.
- **Declaration of compliance.** None exists, and no consensus standard has been chosen as a means of compliance.
- **DO-178C Level C** in the table above is a target. No certification plan or evidence is in this repository.

The source pages were read through a text-extracting fetch on 2026-11-30 and the quotations were not compared byte for byte with the originals; treat section numbers as pointers to check, not as legal advice. Only the United States is covered here.
