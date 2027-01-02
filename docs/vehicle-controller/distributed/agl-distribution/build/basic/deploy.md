---
title: Deploy to board
content_status: authored
agl_branch: master
last_reviewed: '2026-10-10'
---

# Deploy to board

Deploy the artifacts generated in [Build target image](image/index.md), using the selected board's procedure. A WIC disk image, an ext4 filesystem, and a kernel serve different purposes.

| Target | Deployment procedure |
| --- | --- |
| QEMU x86-64 | Use the matching kernel and root filesystem from the build. Follow the [Yocto QEMU guide](https://docs.yoctoproject.org/6.0/dev-manual/qemu.html) to launch the selected image with `runqemu`. |
| Raspberry Pi 4/5 | Decompress the selected WIC image and write it to the board’s boot medium. |
| Another board | Check the board’s BSP, firmware, storage, and display requirements before writing the image. |

Use the image selected in the Basic build table for your target. Do not flash a compressed archive directly or use an IVI image filename for the Flutter Cluster.

## Verify the running system

1. Observe boot on the serial console or QEMU console.
2. Confirm that the selected homescreen or cluster dashboard appears.
3. Check the network and any graphics, audio, or vehicle-data interfaces used by that demo.
4. Save the source revision, image filename, machine, and boot logs.

On the target console:

~~~sh
cat /etc/os-release
systemctl --failed
journalctl -b -p err
~~~

If the UI or a service fails, include the boot logs and image details when [asking for help](../../../../../community-standard/contributing/general-guidelines.md#getting-help). See [Optimize the build for your PC](../index.md#4-optimize-the-build-for-your-pc) for build options.
