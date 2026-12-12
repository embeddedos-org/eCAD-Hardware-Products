# eCAD Hardware Products

[![CI](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/ci.yml/badge.svg)](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/ci.yml)
[![CodeQL](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/codeql.yml/badge.svg)](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/codeql.yml)
[![Scorecard](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/scorecard.yml/badge.svg)](https://github.com/embeddedos-org/eCAD-Hardware-Products/actions/workflows/scorecard.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Hardware design data and tooling for the **EmbeddedOS (EoS)** ecosystem: a
catalog of product designs organised by application domain, original EoS
development boards built from design files, a licence-checked database of
third-party dev-board CAD, and a Python pipeline that validates designs and
writes evidence receipts.

## Status

This is a design and research repository. Nothing in it is a released,
manufactured or certified product.

- **Domain product designs** (`e*_CAD_Design/`): 115 products in the
  inventory are at lifecycle `design`, and the 10 in `future_designs/` are
  `future_concept` (from `tools/catalog/product_inventory.json`). Most carry a
  datasheet, a BOM and a power-budget script. Where a product has
  generated PCB files, the board is placed but **not routed** and footprints
  have no pads (see [Generated product CAD](#generated-product-cad)). Many
  `hardware/pcb` and `hardware/cad` folders only hold a `.gitkeep`.
- **EoS original boards** (`boards/eos/`): 21 boards with KiCad projects,
  Gerbers, BOM, STEP and build reports. None has been manufactured or tested
  on the bench ([boards/eos/README.md](boards/eos/README.md)).
- **Validation pipeline** (`tools/`): Python code with a pytest suite that
  CI runs. Changes since the last tag (v3.0.1) are listed under
  "Unreleased" in [CHANGELOG.md](CHANGELOG.md).

## What is in this repository

### Domain product designs

18 domain directories, plus `future_designs/`:

| Domain | Focus |
|---|---|
| `eAerospace_CAD_Design` | Avionics, flight control, UAV, satellites/CubeSats, ground stations, GNSS, launch and space systems |
| `eConsumer_CAD_Design` | Smart home, personal wearables, smart devices |
| `eCybersecurity_CAD_Design` | Roots of trust, secure elements, HSM/TPM modules, key management, secure boot, zero-trust gateways, tamper detection |
| `eDefense_CAD_Design` | C4ISR, surveillance, ISR payloads, tactical communications, ruggedised computing, sonar, naval and land systems |
| `eEdgeAI_CAD_Design` | Edge AI accelerators, TinyML, NPU subsystems, vision/speech processing, sensor fusion, SLAM, inference servers |
| `eElectronics_CAD_Design` | Electronic components, semiconductor products, emerging technology |
| `eEnergy_CAD_Design` | Battery products, power electronics, renewable energy |
| `eFrontier_CAD_Design` | Research hardware: quantum control, photonics, nanotechnology, neuromorphic, bioelectronics, space robotics, swarms |
| `eHealth365_CAD_Design` | Two-device health monitoring system (smart patch, smart ring) |
| `eIndustrial_CAD_Design` | Industrial sensors, industrial electronics, infrastructure equipment |
| `eMedical_CAD_Design` | Diagnostic, surgical, patient-care and laboratory equipment |
| `eMining_CAD_Design` | Mining equipment, construction robots, industrial safety |
| `eosHealth_CAD_Design` | Four-device wearable health platform (ring, neuro band, key, lab) |
| `ePAM_CAD_Design` | Personal air, ground and suborbital mobility concepts (urban drone, eco car, space shuttle, combo unit) |
| `eRadar360_CAD_Design` | 360° automotive safety device: radar, laser detection, V2X and on-device AI |
| `eRobotics_CAD_Design` | Industrial robots, autonomous systems, robot components |
| `eSmartCity_CAD_Design` | Urban infrastructure, utilities, telecom, public safety, kiosks, street lighting, waste management |
| `eTransport_CAD_Design` | Automotive electronics, rail systems, maritime systems |

`future_designs/` holds concept-stage placeholders (for example `eBCI-Lite`,
`eCubeSat-1U`, `eRover-Mini`); see [future_designs/README.md](future_designs/README.md).

A typical product line looks like this:

```
eAerospace_CAD_Design/
  README.md
  docs/                      business_plan.md, regulatory_path.md
  ebuild_simulation/         eBuild simulation notes
  <product_line>/
    product_datasheet.md
    bom.csv
    simulation/power_budget_sim.py
    hardware/
      pcb/  cad/             generated files or .gitkeep placeholders
```

Some product lines also have KiCad schematics (`*.kicad_sch`, for
example in `ePAM_CAD_Design/` and `eHealth365_CAD_Design/`), companion app
sources, or additional spec documents. Each domain `README.md` lists its own
product lines and status.

### Generated product CAD

Datasheets, BOMs and power simulations for catalog products are generated by
`tools/generate_products.py` from the catalog in `tools/catalog/`
(`components.json`, `taxonomy.json`, `divisions/`), so part facts and costs
are defined once. For products with generated CAD, `tools/cad_render.py`
writes a `.kicad_pcb` (outline, layer stack, design rules, parts placed
without courtyard overlap; **no traces, no pads**), a `.net` with power nets
only, stackup and fabrication notes, a DXF board outline and an OpenSCAD
enclosure. These files are not a fabrication release. The generator checks
internal consistency only; part numbers and prices in `components.json` are
not verified against live distributor data.

### EoS original development boards

[`boards/eos/`](boards/eos/README.md) holds 21 original boards (RP2350, RP2040,
ESP32, ESP32-S3, ATmega328P, STM32F411, LPC55S69, MSP430, TM4C, KL25Z, KE16Z, Renesas RA
and RL78, C2000, iCE40UP5K FPGA, Raspberry Pi CM4/CM5 carriers, and add-on
boards). Each is written as a Python design file in
[`tools/eos_boards/boards`](tools/eos_boards) and built by
`tools/eos_boards/build.py` into a KiCad schematic and board, routed with
Freerouting, and checked with KiCad ERC/DRC and schematic parity. The board
table in [boards/eos/README.md](boards/eos/README.md) records the check
counts from each `build-report.json`. Building requires KiCad 10,
Freerouting 2.4.1 and Java 25+; see
[tools/eos_boards/README.md](tools/eos_boards/README.md).

### Third-party dev-board catalog and CAD mirror

- [`boards/README.md`](boards/README.md): boards that have EoS descriptors
  in the [`eos`](https://github.com/embeddedos-org/eos/tree/master/boards)
  repository, plus a watchlist of boards without one yet (issue #28).
- `tools/devboard_cad/`: board-by-board records of published CAD
  availability. A `true` or `false` claim must carry evidence (retrieved file bytes, or proof of absence from an official source);
  otherwise the value is `null` (unknown). See
  [docs/devboard-cad-database.md](docs/devboard-cad-database.md).
- [`boards/cad/`](boards/cad): copies of manufacturer CAD files whose
  licences allow redistribution, each with an `ATTRIBUTION.md`. CI checks
  them against recorded digests with `tools/devboard_cad/mirror.py check`.

### Other content

- `rtl/`: small Verilog modules (`uart_tx.v`, `uart_rx.v`, `spi_master.v`).
- `parts/silicon/`: sourced records for silicon parts being tracked
  ([parts/silicon/README.md](parts/silicon/README.md)).
- `datasets/cad/`: CAD dataset items (see below).
- `schemas/` and `contracts/`: versioned JSON schemas for the validation
  contract, engineering model, CAD dataset and dev-board records.

## Where it fits in EoS

In the EoS layer model, eCAD-Hardware-Products is the home of layer 1,
physical hardware: board designs, BOMs, power budgets and hardware
validation evidence. Its Python tooling installs only PyPI packages and does
not depend on other EoS repositories;
board software support lives in [`eos`](https://github.com/embeddedos-org/eos),
and simulation in [EoSim](https://github.com/embeddedos-org/EoSim).

## Quick start

Requires Python 3.10 or newer (CI tests 3.10, 3.11 and 3.12).

### Power-budget simulations

The power-budget scripts use only the standard library, except
`eosHealth_CAD_Design/HEALTH-KEY-ULTRA`, which needs `numpy` and `matplotlib`
(the HEALTH-RING, HEALTH-BAND-Neuro and HEALTH-LAB signal simulations also
use `numpy`):

```bash
cd eAerospace_CAD_Design/avionics/simulation/
python3 power_budget_sim.py
```

Running a script prints the power table and bus current. It does not mean
the product is validated.

### Install tooling and run the tests

```bash
python3 -m pip install -r tools/requirements.txt
python3 -m pip install pytest
python3 run_all_tests.py          # runs pytest over tests/
```

Optional tools turn more checks on; without them the related tests skip, or
cases report `BLOCKED`, and never count as passes:

- `ngspice` (electrical dataset item) and Icarus Verilog (digital dataset item)
- KiCad `kicad-cli` (declared KiCad cases) and OpenSCAD (enclosure rendering)
- `tools/requirements-cad.txt` (OpenCASCADE and MuJoCo, Python 3.11+, about
  280 MB) for the mechanical dataset item

`tools/requirements.txt` explains each dependency and how to install it.

### Product validation (V0-V4)

`tools/catalog/product_inventory.json` is the full product execution set. The
v1 contract is documented in
[docs/hardware-validation-contract-v1.md](docs/hardware-validation-contract-v1.md).

```bash
python3 tools/validate_products.py discover        # inventory drift
python3 tools/validate_products.py capabilities    # which local tools are available

python3 tools/validate_products.py validate --all \
  --output /tmp/ecad-validation --mode evidence
python3 tools/validate_products.py verify-bundle /tmp/ecad-validation/bundle.json
```

`--mode evidence` succeeds when the selected inventory was executed and valid
hash-bound receipts were written. Individual products may still be `FAIL`,
`BLOCKED`, `INCONCLUSIVE` or `NOT_RUN`. `--mode gate` succeeds only when every
selected product has real `PASS` evidence for V0, V1, V2, V3 and V4.
Historical baseline entries never waive a failed or missing requirement.

### CAD dataset and engineering model

`datasets/cad/` holds three dataset items for the multi-domain validation
work (issue #27): `robotic_joint_001` (mechanical, STEP),
`servo_supply_001` (electrical, SPICE) and `uart_loopback_001` (digital,
Verilog). Each item carries its source files, design intent and
machine-readable requirements. The pipeline builds an engineering model in
which every value states its source and status, then runs V0-V4 with the
domain's simulator. `UNKNOWN` values are never filled in; a requirement that
depends on one is `BLOCKED`.

```bash
python3 -m pip install -r tools/requirements.txt -r tools/requirements-cad.txt
python3 tools/cad_dataset.py check    datasets/cad/robotic_joint_001
python3 tools/cad_dataset.py validate datasets/cad/robotic_joint_001 --output /tmp/joint-run
```

The electrical and digital items need only `tools/requirements.txt` plus
ngspice or Icarus Verilog. See [datasets/cad/README.md](datasets/cad/README.md)
and [docs/cad-dataset-engineering-model-v1.md](docs/cad-dataset-engineering-model-v1.md).

## Repository layout

```
e*_CAD_Design/      domain product designs (18 domains)
future_designs/     concept-stage product placeholders
boards/             dev-board catalog, EoS original boards (eos/), third-party CAD mirror (cad/)
datasets/cad/       CAD dataset items for the engineering-model pipeline
rtl/                Verilog modules
parts/silicon/      tracked silicon part records
schemas/ contracts/ versioned JSON schemas and validation contracts
tools/              generators, validators, eos_boards builder, devboard_cad, ecad_model, ecad_validation
tests/              pytest suite (unit, functional, simulation, performance) and a mutation script
docs/               design docs, wiki pages, book sources, project page (docs/site)
```

## Documentation

- [docs/hardware-validation-contract-v1.md](docs/hardware-validation-contract-v1.md): V0-V4 validation contract
- [docs/cad-dataset-engineering-model-v1.md](docs/cad-dataset-engineering-model-v1.md): CAD dataset and engineering model
- [docs/electrical-domain-v1.md](docs/electrical-domain-v1.md) and [docs/digital-domain-v1.md](docs/digital-domain-v1.md): electrical and digital domain adapters
- [docs/devboard-cad-database.md](docs/devboard-cad-database.md): dev-board CAD database and mirror
- [boards/eos/README.md](boards/eos/README.md) and [tools/eos_boards/README.md](tools/eos_boards/README.md): EoS original boards and their builder
- [docs/wiki/](docs/wiki/Home.md): wiki pages
- [TESTING.md](TESTING.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md)
- Project page: <https://embeddedos-org.github.io/eCAD-Hardware-Products/> (deployed from `docs/site/`)

## Contributing

Pull requests are welcome. Use a feature branch and
[Conventional Commits](https://www.conventionalcommits.org/), and run
`python3 run_all_tests.py` before opening a PR. See
[CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Note that the "Development Setup" section of CONTRIBUTING.md still shows a
CMake/C11 build; this repository has no top-level CMake project, so use the Python
commands above. Changes to `boards/eos/` have extra licence terms, described
in CONTRIBUTING.md.

## License

MIT, Copyright (c) 2024-2026 EmbeddedOS (EoS) Research Foundation; see
[LICENSE](LICENSE).

One exception: the EmbeddedOS original boards in [boards/eos](boards/eos), their design
files and the footprint library drawn for them are Copyright (c) 2026 Kartikeydheer Srivastava,
all rights reserved, and are not under the MIT licence. The exact files are listed in
[boards/eos/README.md](boards/eos/README.md#licence).

Files mirrored under [boards/cad](boards/cad) keep their manufacturers' licences; each
board's `ATTRIBUTION.md` names the licence.
