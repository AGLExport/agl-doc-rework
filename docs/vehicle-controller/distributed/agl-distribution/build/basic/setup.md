---
title: Setup build environment
content_status: authored
agl_branch: master
last_reviewed: '2026-10-10'
---

# Setup build environment

Prepare a Linux build host and obtain the AGL source before selecting a Basic demo.

1. Follow [Prepare the build environment](../../../../../common/prepare-your-build-environment.md).
2. Follow [Download the AGL source code](../../../../../common/download-agl-source-code.md). Set `AGL_SOURCE` to the directory containing the downloaded `meta-agl` layer. For a master checkout, use `export AGL_SOURCE="$AGL_TOP/master"`.
3. Check the board support package (BSP) for the target machine and any required firmware.
4. Follow [Initialize the build environment for Basic](../initializing-your-build-environment.md#examples-of-basic-architecture) to select the machine and features.

The following example targets Raspberry Pi 4:

~~~sh
cd "$AGL_SOURCE"
source meta-agl/scripts/aglsetup.sh -m raspberrypi4 -b build-basic-rpi4 agl-demo
~~~

For QEMU x86-64, use `-m qemux86-64 -b build-basic-qemu` in a fresh shell. For Raspberry Pi 5, use `-m raspberrypi5 -b build-basic-rpi5`.

The setup script leaves the shell in the initialized build environment. Inspect `conf/local.conf` and `conf/bblayers.conf` before building:

~~~sh
printf '%s\n' "$BUILDDIR"
bitbake-getvar MACHINE
~~~

Record the source manifest, machine, features, and build directory. Run `"$AGL_SOURCE/meta-agl/scripts/aglsetup.sh" -h` to see the available setup options. See [Optimize the build for your PC](../index.md#4-optimize-the-build-for-your-pc) for build settings.

Continue with [Build target image](image/index.md). All three Basic demo targets use this feature selection; choose the recipe separately.
