# AGL Distribution

<img src="../../../common/image/agl-ivi.png" alt="AGL IVI." width="300">   <img src="../../../common/image/agl-ic.png" alt="AGL IC." width="300">   <img src="../../../common/image/agl-gw.png" alt="AGL IC." width="300">

To build a demo from source, follow [Build AGL Distribution](build/index.md).

## AGL distribution assets

The AGL distribution provides two profiles:

- **In-Vehicle Infotainment (IVI):** A software platform for in-vehicle infotainment systems.
- **Instrument Cluster (IC):** A software platform for the graphical display portion of instrument cluster systems.
- **Gateway (GW):** A software platform for the graphical display portion of instrument cluster systems.

They are built based on either an experimental design approach or a near-production design approach.

| Profile | Design approach | Name | Overview |
| --- | --- | --- | --- |
| IVI | near-production | Flutter based IVI demo | AGL IVI with a Flutter-based application runtime environment. |
| IVI | near-production | Qt6 based IVI demo | AGL IVI with a Qt 6-based application runtime environment. |
| IVI | experimental | Momi IVI demo | AGL demo software for use as a guest in an integrated system. |
| IC | experimental | Flutter based IC demo | AGL Flutter IC demo built on the AGL IVI software stack using Flutter. |
| IC | near-production | Qt based IC demo | AGL IC demo built on the AGL IC software stack using Qt. |
| IC | experimental | Slint based IC demo | AGL IC demo built using Slint with a Rust runtime on an experimental basis. |
| GW | experimental | Gateway demo | Demo for connected gateway. |


