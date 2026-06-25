# CPO and Silicon Photonics Playbook

Use this for CPO, LPO, silicon photonics, optical engines, 800G, 1.6T, 3.2T, NVLink-scale networking, and AI cluster bandwidth prompts.

## System Change

AI clusters increase bandwidth, latency, and power pressure. The research question is not "who sells optical modules?" but "which layer becomes hard to scale when electrical links and pluggable optics hit power, density, or reach limits?"

## Layer Map

1. End demand: hyperscalers, AI labs, GPU clusters, switch vendors.
2. Architecture: Ethernet, InfiniBand, NVLink/NVLink Fusion-style ecosystems, co-packaged optics, linear pluggable optics.
3. Modules: 800G, 1.6T, 3.2T, optical engines, transceivers.
4. Optical devices: CW laser, EML, DFB, VCSEL where relevant, photodiodes, modulators.
5. Silicon photonics: PIC design, foundry, coupling, packaging.
6. Electronics: DSP, TIA, driver, retimer, switch ASIC adjacency.
7. Manufacturing: active alignment, burn-in, test, reliability qualification.
8. Materials: InP, GaAs, silicon photonics wafers, specialty substrates.

## Scarce-Layer Signals

- Customers need lower power per bit or higher density.
- Few suppliers can qualify lasers, optical engines, or burn-in/test at target speed.
- Qualification is slow because reliability, temperature, and coupling losses matter.
- A small company has reference-design status, ecosystem integration, or customer validation.
- Revenue mix or backlog begins moving from legacy optics into AI cluster products.

## Evidence To Prioritize

- Official partner announcements with module vendors, foundries, switch vendors, or hyperscaler ecosystem participants.
- Product qualification updates for 800G, 1.6T, or higher-speed lanes.
- Capacity expansion tied to lasers, PICs, packaging, or testing.
- Gross margin and mix shift toward AI datacenter products.
- Patents, standards, conference papers, OFC presentations, and technical demos.

## Common False Positives

- "Silicon photonics" mentioned in marketing without customer qualification.
- Optical-module exposure without control of scarce device, packaging, or test layer.
- Social-media price action replacing evidence.
- A supplier with good technology but no path to volume manufacturing.

## Kill Switches

- Customers delay CPO/LPO adoption.
- Alternate suppliers qualify faster than expected.
- Power savings or reliability fail to beat incumbent designs.
- Revenue does not move despite product announcements.
- Financing needs dilute shareholders before volume ramps.


