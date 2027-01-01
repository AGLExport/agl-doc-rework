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
| QEMU x86-64 | [x86 build and boot instructions](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/06_Building_the_AGL_Image/01_Building_the_AGL_Image/): use matching kernel/filesystem artifacts and its QEMU command. |
| Raspberry Pi 4/5 | [Raspberry Pi build and boot guide](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/06_Building_the_AGL_Image/03_Building_for_Raspberry_Pi_x/): decompress the selected WIC image and write the board's boot medium. |
| Another board | [Supported hardware](https://docs.automotivelinux.org/en/master/02_Hardware_Support/01_Supported_Hardware_Overview/): check its BSP, firmware, storage, and display requirements. |

Substitute the image selected in the Basic build table into the board guide. Do not flash a compressed archive directly or use an IVI image filename for the Flutter Cluster.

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

If the UI or a service fails, include the boot logs and image details when [asking for help](../../../../../community-standard/contributing/general-guidelines.md#getting-help). See [Customizing your build](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/05_Customizing_Your_Build/) for build options.
