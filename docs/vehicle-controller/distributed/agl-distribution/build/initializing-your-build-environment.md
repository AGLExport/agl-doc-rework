---
template: subsection.html
---

## Initialize the build environment

Choose a configuration for your demo before running `aglsetup.sh`.

- [Basic architecture](../architecture.md#basic-architecture) covers Flutter IVI,
  Qt IVI, and the Flutter instrument cluster built on the IVI stack.
- [Lean architecture](../architecture.md#lean-architecture) covers standalone
  Qt and Slint instrument clusters.

After you [download the AGL source code](../../../../common/download-agl-source-code.md),
open a Bash shell with `AGL_SOURCE` set to your checkout. Source
`meta-agl/scripts/aglsetup.sh` to generate the build configuration and
enter the build directory in the current shell.

### AGL machines (board support)

Use `-m` to select the machine and `-b` to name the build directory.
The following board lists are provisional. For a virtual machine, use
`qemux86-64` to target QEMU on x86-64. **Table 1** lists frequently used machines.

**Table 1.** *Frequently Used Machines*

| machine | Support status | boards |
| --- | --- | --- |
| sparrow-hawk | Official | [Retronix Sparrow Hawk](https://rcar-community.github.io/Sparrow-Hawk/index.html) |
| qemux86-64 | Official | On QEMU |
| qemuarm64 | Official | On QEMU |
| raspberrypi5 | Official | [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) |
| raspberrypi4 | Official | [Raspberry Pi 4](https://www.raspberrypi.com/products/raspberry-pi-4-model-b/) |
| ~~h3ulcb~~ | Official | [AGL Reference Hardware](https://lf-automotivelinux.atlassian.net/wiki/x/CgAFAQ) |
| ~~h3ulcb~~ | Official | [R-Car Starter Kit Premier](https://elinux.org/R-Car/Boards/H3SK) |
| nanopc-t6 | Community | [NanoPC-T6](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6) |
| visionfive2 | Community | [VisionFive 2](https://www.starfivetech.com/en/index.php?s=hardware&c=show&id=14) |


### AGL features

<!-- TODO: Explain the AGL features and their effects on the build in a separate page. -->

Choose the feature combination for your architecture type from **Table 2**.
Pass the features after the machine and build directory options in
`aglsetup.sh`. For development, add `agl-devel` to the standard selection.

**Table 2.** *AGL features by architecture type*

| Architecture type | Standard build | Development build |
| --- | --- | --- |
| Basic | `agl-demo` | `agl-demo agl-devel` |
| Lean | `agl-demo agl-ic` | `agl-demo agl-ic agl-devel` |

### Setting up the build tree

Use a fresh shell and a separate build directory when changing the machine
or feature selection. Run one example for your target.

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m MACHINE -b build-directory-name AGLFEATURES
```

#### Examples of basic architecture

The [Basic architecture](../architecture.md#basic-architecture) supports
two in-vehicle infotainment (IVI) demos, [Flutter IVI](../demo-catalog.md#flutter-based-ivi-demo)
and [Qt 6 IVI](../demo-catalog.md#qt6-based-ivi-demo). The
[Flutter instrument cluster](../demo-catalog.md#flutter-based-ic-demo)
also uses the IVI stack.

##### Sparrow Hawk

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m sparrow-hawk -b build-sparrow-hawk agl-demo
```

##### QEMU x86-64

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m qemux86-64 -b build-qemu agl-demo
```

##### Raspberry Pi 5

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m raspberrypi5 -b build-rpi5 agl-demo
```

##### Development build

For any of these targets, add `agl-devel` after `agl-demo` and use a separate
build directory. This example prepares a development build for QEMU.

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m qemux86-64 -b build-qemu agl-demo agl-devel
```

#### Examples of lean architecture

The [Qt cluster demo](../demo-catalog.md#qt-based-ic-demo) and the
[Slint cluster demo](../demo-catalog.md#slint-based-ic-demo) both use the
[Lean architecture](../architecture.md#lean-architecture). Choose the demo
when you select the BitBake image target.

##### Sparrow Hawk

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m sparrow-hawk -b build-sparrow-hawk-lean agl-demo agl-ic
```

##### QEMU x86-64

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m qemux86-64 -b build-qemu agl-demo agl-ic
```

##### Raspberry Pi 5

```sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m raspberrypi5 -b build-rpi5 agl-demo agl-ic
```

### Verify the configuration

After the script finishes, check the build directory and the machine
selected by BitBake.

```sh
printf '%s\n' "$BUILDDIR"
bitbake-getvar MACHINE
```

Check that the directory matches the name passed to `-b` and that
`MACHINE` matches the value passed to `-m`. The generated configuration
is in `conf/local.conf` and `conf/bblayers.conf`.

