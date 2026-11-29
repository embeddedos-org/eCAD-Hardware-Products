# Security Appliances — Product Datasheet
> **Revision:** v1.0 | **Date:** 2026-06-03 | **Status:** Design Phase

## Product Family

| Model | Type | Standard |
|---|---|---|
| eHSM-Pro | Hardware security module | FIPS 140-3 Level 3 |
| eFirewall-10G | 10GbE hardware firewall | Common Criteria EAL4+ |
| eEncrypt-Module | AES-256/RSA-4096 encryption module | FIPS 140-3 Level 2 |
| eSecComm | Secure communication device | NSA Suite B |
| eIDVerify | Identity verification terminal | FIPS 201-3 |

## Electrical Specifications — eHSM-Pro
| Parameter | Specification |
|---|---|
| **CPU** | NXP LS1046A (quad Cortex-A72, security extensions) |
| **Crypto engine** | Dedicated AES/RSA/ECC hardware accelerator |
| **Key storage** | Tamper-evident battery-backed SRAM |
| **RNG** | True hardware RNG (NIST SP 800-90B) |
| **Tamper response** | Zeroize keys in <1ms on tamper |
| **Interfaces** | PCIe ×4, USB 3.0, Ethernet ×2 |
| **FIPS** | FIPS 140-3 Level 3 |
Key capacity: TBD — pinned by the chosen secure-element / HSM module datasheet and its FIPS 140-3 certificate (neither named yet).
Host API: sign / attest / provision / zeroize — an EoS design choice. CSA Matter 1.6.1 Core Spec doc 23-27349 Ch. 5 (commissioning) + attestation chapters define what the host must be able to do; they do NOT define the host↔HSM command surface.
Total power under 10 W at 1.2 GHz for convection-cooled designs (NXP LS1046A fact sheet); rails and draw per LS1046A datasheet Rev. 1, 03/2018, §3 Electrical characteristics. Tamper-battery budget: TBD (Specify decision).
Thermal monitoring unit (TMU) per LS1046A datasheet; package 780 FC-PBGA, 23×23 mm. Thermal max ~8–15 W @ 105 °C Tj, AEC-Q100 Grade 3 achievable (NXP portfolio deck, secondary).
780-pin FCBGA, 23×23 mm, 0.8 mm pitch (LS1046A datasheet §2 pin assignments / ball layout).
Safe state: zeroize <1 ms on tamper. Zeroization per FIPS 140-3 (NIST CMVP). Tamper-event disclosure per Matter Product Security 1.1 + EU CRA: early warning within 24 h, fuller notice within 72 h of an actively exploited vulnerability (CRA requirement since 11 Sep 2026).
