---
title: Setup build environment
content_status: authored
agl_branch: master
last_reviewed: '2026-10-10'
---

# Setup build environment

Prepare a Linux build host and obtain the AGL source before selecting a Basic demo.

1. Complete [Prepare a build host](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/02_Preparing_Your_Build_Host/).
2. Follow [Download AGL source](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/03_Downloading_AGL_Software/). Set `AGL_SOURCE` to the directory containing the downloaded `meta-agl` layer. For a master checkout, use `export AGL_SOURCE="$AGL_TOP/master"`.
3. Check the [supported hardware overview](https://docs.automotivelinux.org/en/master/02_Hardware_Support/01_Supported_Hardware_Overview/) and the chosen board's BSP requirements.
4. Initialize a fresh build directory with `agl-demo`.

The following example targets Raspberry Pi 4:

~~~sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m raspberrypi4 -b build-basic-rpi4 agl-demo
~~~

For QEMU x86-64, use `-m qemux86-64 -b build-basic-qemu` in a fresh shell. For Raspberry Pi 5, use `-m raspberrypi5 -b build-basic-rpi5`. Complete the [x86 build guide](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/06_Building_the_AGL_Image/01_Building_the_AGL_Image/) or [Raspberry Pi](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/06_Building_the_AGL_Image/03_Building_for_Raspberry_Pi_x/) prerequisites for that target.

The setup script leaves the shell in the initialized build environment. Inspect `conf/local.conf` and `conf/bblayers.conf` before building:

~~~sh
printf '%s\n' "$BUILDDIR"
bitbake-getvar MACHINE
~~~

Record the source manifest, machine, features, and build directory. [Initialize the build environment](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/04_Initializing_Your_Build_Environment/) explains setup options. [Customizing your build](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/05_Customizing_Your_Build/) covers build configuration.

Continue with [Build target image](image/index.md). All three Basic demo targets use this feature selection; choose the recipe separately.
