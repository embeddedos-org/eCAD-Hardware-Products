# Urban Infrastructure — Product Datasheet
> **Revision:** v1.0 | **Date:** 2026-06-03 | **Status:** Design Phase

## Product Family

| Model | Type | Standard |
|---|---|---|
| eTrafficCtrl | AI-powered traffic light controller | IEC 62264, NTCIP 1202 |
| eParkSensor | Smart parking sensor | ISO 14906 |
| eStreetLight | Smart LED streetlight controller | IEC 60598-2-3 |
| eEnvStation | Environmental monitoring station | EN 15267-1:2023, CEN/TS 17660-1:2021, CEN/TS 17660-2:2024 |
| eSafety-Cam | Public safety AI camera | IEC 62676 |

## Electrical Specifications — eTrafficCtrl
| Parameter | Specification |
|---|---|
| **MCU** | NXP i.MX 8M Plus (AI traffic optimization) |
| **Connectivity** | 4G LTE, Wi-Fi 6, Ethernet, V2X (C-V2X, 3GPP PC5 sidelink; US 5.9 GHz band per FCC DA 25-125, ET Docket 19-138) |
| **Sensors** | Radar vehicle detection, camera AI |
| **Power** | 230VAC mains + UPS backup |
| **Communication** | NTCIP 1202, SNMP, MQTT |
| **Operating temp** | -40°C to +70°C |
| **IP Rating** | IP66 |

## Electrical Specifications — eEnvStation
> **Status:** Specify stage — see `eenvstation-spec.md` (EN5, 2026-12-03). This section covers eEnvStation only; the other products in this datasheet are unchanged.

| Parameter | Specification |
|---|---|
| **MCU** | STM32U575 Cortex-M33 (PROPOSED — eCS-200 lineage; see spec §5.4) |
| **Sensors** | PM2.5/PM10, NO2, O3, CO2 + temperature / RH / pressure / wind |
| **Deployment** | Three co-located units at one street-canyon site + one distant gradient node |
| **Connectivity** | LoRaWAN via eIoT-GW; NB-IoT fallback, node-side (gateway leg open — see spec §5.2) |
| **Reporting** | Hourly European AQI |
| **Safe state** | Flag readings invalid/stale + drift alarm on sensor fault, reference-channel disagreement, or link loss; never synthesize concentrations; never clear an exceedance on stale data |
| **Standards** | CEN/TS 17660-1:2021, CEN/TS 17660-2:2024, EN 15267-1:2023, EN 15267-2:2023, IEC 61010-1 Ed. 3.1 |
