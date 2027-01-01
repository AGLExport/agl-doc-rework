---
title: Build target image
content_status: authored
agl_branch: master
last_reviewed: '2026-10-10'
---

# Build target image

Run BitBake from the shell initialized in [Setup build environment](../setup.md). Select one recipe based on the [Basic AGL system](../index.md).

| Demo | `IMAGE_TARGET` |
| --- | --- |
| Flutter IVI | `agl-ivi-demo-flutter` |
| Qt IVI | `agl-ivi-demo-qt` |
| IVI-based Flutter Cluster | `agl-cluster-demo-flutter` |

This example builds the Flutter IVI demo. Replace the target value with the selected recipe when choosing another demo.

~~~sh
IMAGE_TARGET=agl-ivi-demo-flutter
bitbake "$IMAGE_TARGET"
bitbake-getvar -r "$IMAGE_TARGET" DEPLOY_DIR_IMAGE
bitbake-getvar -r "$IMAGE_TARGET" IMAGE_LINK_NAME
bitbake-getvar -r "$IMAGE_TARGET" IMAGE_NAME_SUFFIX
~~~

Use the reported deployment directory and filenames. Raspberry Pi 4 uses the output machine `raspberrypi4-64`; Raspberry Pi 5 uses `raspberrypi5`. Current board disk images are generally compressed WIC files, while QEMU launch procedures can use a kernel and ext4 filesystem. The actual recipe configuration determines output types.

The [generic image build reference](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/06_Building_the_AGL_Image/01_Building_the_AGL_Image/) explains build output and the [image catalog](https://docs.automotivelinux.org/en/master/01_Getting_Started/02_Building_AGL_Image/07_Available_Demo_Images/) describes variants. Supporting guides cover [Flutter IVI](../reference/ivi/index.md#flutter-ivi-demo), [Qt IVI](../reference/ivi/index.md#qt-ivi-demo), and [Flutter Cluster](../reference/ivi/index.md#ivi-based-flutter-cluster).

Keep all required boot artifacts from this build together. Continue with [Deploy to board](../deploy.md).
