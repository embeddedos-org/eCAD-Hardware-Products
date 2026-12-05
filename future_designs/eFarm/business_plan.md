# 🌾 eFarm — Business / Donor Plan (concept)

> **Status:** Concept — Specify stage 2026-12-02 (see `efarm-spec.md`)
> **Donor tier:** $1 K — equip a 25-acre cooperative farm.

## What a donor funds

Half a billion smallholder farmers feed a third of the world. They lose 20–40 % of yield to drought, disease, and timing decisions made without data. eFarm puts a $40 sensor under each acre and sends crop-stress and irrigation alerts to a phone via LoRaWAN — no cell tower required.

## Cost outline (placeholder)

| Line | Estimate |
|---|---|
| BOM per node (qty 1) | $65.10 CO₂ variant / $39.10 base (recomputed 2026-12-02 from `bom.csv`; SCD41 optional — base meets the $40 target, see `efarm-spec.md` §5.4) |
| BOM per node (qty 10k) | ~$32 (carried estimate — no 10k pricing in any source) |
| Gateway (RAK7268V2) | ~$120 each, covers ~10 km radius |
| Mobile app + dashboard | Reuse eOffice + eAI (zero marginal) |

Note: 25 base nodes + gateway = $1,097.50 at qty-1 pricing — $97.50 over the
$1K tier (see `efarm-spec.md` §5.4). The tier holds only at the carried ~$32/node
estimate ($920) and is therefore conditional, not met.

## Regulatory path

LoRaWAN regional bands (EU868 first; AS923/IN865 South-Asia lane; US915 listed);
RoHS; no medical claims. Regulation (EU) 2023/1230 applies 20 Jan 2027.
ISO/FDIS 24882 product-cybersecurity watch (stage 50.00, FDIS registered
2026-10-22). FSMA 204 24-hour traceability model for gateway/cloud records
(design pattern, not a compliance claim — see `efarm-spec.md` §7).

## Go-to-market / distribution

Partner with FAO, One Acre Fund, Digital Green; donor sponsors a cooperative; subscription-free for smallholders.

## EmbeddedOS components leveraged

- eos (low-power kernel)
- eAI (crop-stress + drought prediction)
- AG1 LoRaWAN backend (eos/net + eNet contract + eSec key provisioning) — this
  replaces the previous "eIPC (LoRa mesh transport)" line, which was wrong:
  eIPC carries no LoRa transport

> All numbers are **concept-stage estimates**. They will be sharpened when
> this design graduates from `future_designs/` to its own top-level
> directory under [`eCAD-Hardware-Products`](https://github.com/embeddedos-org/eCAD-Hardware-Products).
