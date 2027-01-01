---
title: In-Vehicle Infotainment
content_status: authored
agl_branch: master
last_reviewed: '2026-10-10'
---

# In-Vehicle Infotainment

Choose a demo image for your target board. The IVI family includes two
infotainment demos and a Flutter instrument cluster. All three use the
same build environment.

1. Follow [Setup build environment](../../setup.md) to initialize
   your machine with the `agl-demo` feature.
2. In the initialized build shell, run the command for your chosen image.
   See [Build target image](../../image/index.md) for how to inspect the
   output filenames.

## Flutter IVI demo

Choose this image for an infotainment system with an integrated Flutter
homescreen. The [basic architecture](../../../../architecture.md#basic-architecture)
shows how the Flutter applications use AGL services.

```sh
bitbake agl-ivi-demo-flutter
```

## Qt IVI demo

Choose this image for a Qt homescreen and launcher that open individual
applications. See [Qt IVI](../../../../architecture.md#qt-ivi) for the
application layout and service interfaces.

```sh
bitbake agl-ivi-demo-qt
```

## IVI-based Flutter Cluster

Choose this image for an instrument cluster built on the IVI software stack.
It uses the [Flutter cluster application](../../../../architecture.md#flutter-based-instrument-cluster)
and differs from the dedicated Qt and Slint cluster profiles.

```sh
bitbake agl-cluster-demo-flutter
```

## Deploy and verify the image

Use the artifacts for your selected machine in `tmp/deploy/images/<machine>/`.
Check the image variant against the integration guide for your target when
choosing a guest image or changing where services run.

Follow the [deployment instructions](../../deploy.md) for your board. Confirm
that the selected homescreen or cluster dashboard starts and record the build
identifier.
