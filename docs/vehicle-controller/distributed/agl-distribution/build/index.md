# Build AGL Distribution

Choose a demo from the [Demo Catalog](../demo-catalog.md) and decide where to
run it. This guide explains how to build an AGL image from source for a
physical board or a virtual machine in QEMU.

## Build workflow

**Figure 1** shows the five steps from preparing your PC to building an
image for your target. The following sections explain each step in order.

![Five steps for building AGL, with separate paths for QEMU and hardware targets](image/agl-build-workflow.svg){ width="800" }

**Figure 1.** *AGL build workflow.*

### 1. Prepare the build environment

Follow [Prepare the build environment](../../../../common/prepare-your-build-environment.md)
to check your PC's specifications and available disk space, install the
required packages, and verify the build tools.

### 2. Download the AGL source code

Follow [Download the AGL source code](../../../../common/download-agl-source-code.md)
to choose a branch, initialize the manifest, and download the source with Repo.

### 3. Initialize the build environment

Follow [Initialize the build environment](initializing-your-build-environment.md)
to configure `aglsetup.sh` for Sparrow Hawk, QEMU x86-64, or Raspberry Pi 5.

- [Basic](initializing-your-build-environment.md#examples-of-basic-architecture) for Flutter IVI,
  Qt IVI, or the IVI-based Flutter instrument cluster.
- [Lean](initializing-your-build-environment.md#examples-of-lean-architecture) for a standalone
  Qt or Slint instrument cluster.

### 4. Optimize the build for your PC

Review the [build configuration options](https://docs.yoctoproject.org/6.0/dev-manual/speeding-up-build.html)
before running BitBake. Adjust the number of parallel tasks to suit the CPU
and memory available on your PC.

### 5. Build the image

Run BitBake in the initialized shell with the image target for your demo.
For example, to build the Flutter IVI demo, run

```sh
bitbake agl-ivi-demo-flutter
```

For Flutter IVI, Qt IVI, and the Flutter instrument cluster, the
[IVI build reference](basic/reference/ivi/index.md) lists the targets.
The [image build guide](basic/image/index.md) explains how to find
the output files. Then [deploy and verify the image](basic/deploy.md)
on your board or in QEMU.
