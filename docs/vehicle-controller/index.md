# Base platform for Vehicle Controller

AGL provides platforms for vehicle-resident software, including infotainment and Instrument Cluster demonstrations. This chapter groups the platforms by how workloads share computing resources and operating systems. Use [Introduction](../introduction/index.md#vehicle-ee-architectures) for their relationship to vehicle E/E architecture.

| System | Execution model | Development route |
| --- | --- | --- |
| [Distributed system](distributed/index.md) | One Linux kernel and userland per standalone deployment | AGL Distribution, then its demo and build guides |
| [Small-scale integrated system](small-integrated/index.md) | Two or more functions share a container or KVM host | Container integration or KVM based integration |
| [Large-scale integrated system](large-integrated/index.md) | SoDeV combines guest systems and mixed-criticality workloads | SoDeV architecture, then Build SoDeV |

Select the workload and isolation model before the board and build configuration. A distributed AGL image can also supply a guest in an integrated platform; follow that integration's procedure when assembling host and guest artifacts.
