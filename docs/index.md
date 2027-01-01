# AGL Documentation

## Welcome to the Automotive Grade Linux Documentation

This is the top level of the Automotive Grade Linux (AGL) documentation tree.
The AGL documentation is always a work in progress because we follow a code-first development approach.
If you find any errors or inaccuracies in the documentation, please file a Jira issue and/or submit a patch.

**AGL welcomes your contributions!**

## Table of contents

- **[AGL Overview](organization/index.md)**  
  AGL organization overview.

- **[Introduction](organization/index.md)**  
  Background of AGL: Vehicle architecture and other automotive trends.

- **[Vehicle Controller](vehicle-controller/index.md)**  
  Top level guide for various AGL systems.

    - **[Distributed System](vehicle-controller/distributed/index.md)**  
      Standalone AGL-based systems such as IVI (In-Vehicle Infotainment) systems, instrument clusters, and other vehicle systems.  
      ![AGL IVI Logo](common/image/agl-ivi.png){ width="100" }  ![AGL IC Logo](common/image/agl-ic.png){ width="100" }

        - [Build AGL Distribution](vehicle-controller/distributed/agl-distribution/build/index.md) to build and run an IVI or instrument cluster demo.

    - **[Small Integrated System](vehicle-controller/small-integrated/index.md)**  
      An AGL base platform for small-scale integrated systems such as cockpit domain controllers.  
      ![AGL container Logo](common/image/container-integ.png){ width="100" }  ![AGL KVM Logo](common/image/kvmbanner.png){ width="100" }

    - **[Large Integrated System](vehicle-controller/large-integrated/index.md)**  
      The AGL SoDeV platform for large-scale integrated systems such as high-performance computing (HPC)-based central controllers.  
      ![AGL SoDeV Logo](common/image/sodev.png){ width="100" }

- [Guides](guides/index.md)
    - [Local preview](guides/local-preview/index.md)
        - [Set up Python](guides/local-preview/setup.md)
        - [Run the preview server](guides/local-preview/serve.md)
- [How to contribute to the documentation](community-standard/contributing/index.md#improve-the-documentation)
