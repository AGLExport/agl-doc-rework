# Build AGL Distribution

Use this guide to build an AGL demo image from source, deploy it to a
board or virtual machine, and verify that the selected interface starts.
The current instructions cover Flutter IVI, Qt IVI, and the IVI-based
Flutter instrument cluster.

## Basic AGL system

Start with the [Basic AGL system](basic/index.md) overview to choose a
demo and understand the build sequence.

1. [Set up the build environment](basic/setup.md) to prepare the host,
   download the source, and initialize a build directory for your target.
2. [Build the target image](basic/image/index.md) with BitBake and identify
   the output files for your machine. The [IVI build reference](basic/reference/ivi/index.md)
   lists the recipe and build command for each of the three demos.
3. [Deploy and verify the image](basic/deploy.md) on your board or in QEMU.
   Confirm that the homescreen or cluster dashboard appears and save the
   build details and boot logs.
