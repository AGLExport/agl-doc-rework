---
template: subsection.html
---

## Prepare the build environment

Use this guide to prepare a Linux PC for building AGL images with BitBake
on Yocto Project 6.0 (Wrynose).

### Recommended build machine

Check the specifications of the PC you will use to compile AGL. The build
machine runs BitBake and stores the source code, intermediate files, and
finished images.

| Component | Minimum | Mid-Range | High-End |
| --- | --- | --- | --- |
| CPU | 4 Cors | 16 Thread or Cores | 32 Thread or Cores |
| Memory | 32GB | 64GB | 128GB |
| Storage (free space) | 500GB | 500GB | 1TB |

### Check the host and available disk space

AGL recommends a native Linux host. Check your distribution and release
against the [Yocto Project 6.0 system requirements][yocto]. Supported
examples include Ubuntu 24.04 LTS, Ubuntu 26.04 LTS, and openSUSE Leap 16.0.

Check the free space on the filesystem where you will store the source
and build output. Run this command from the directory you plan to use.

```sh
df -h .
```

### Install the host packages

Follow the [Wrynose build host requirements][packages] to install the
required packages. AGL also requires `curl` on the build host. Install it
if it is missing.

#### Ubuntu 24.04 LTS and 26.04 LTS

1. Install the packages for a headless build host and `curl`.

    ```sh
    sudo apt-get update
    sudo apt-get install build-essential chrpath cpio curl debianutils diffstat \
        file gawk gcc git iputils-ping libacl1 libcrypt-dev locales python3 \
        python3-git python3-jinja2 python3-pexpect python3-pip python3-subunit \
        python3-websockets socat texinfo unzip wget xz-utils zstd
    ```

2. Check that the `en_US.UTF-8` locale is available.

    ```sh
    locale -a | grep -i '^en_US\.utf8$'
    ```

    If the command prints nothing, run `sudo dpkg-reconfigure locales`,
    select `en_US.UTF-8`, and repeat the check.

!!! note "BitBake and AppArmor on Ubuntu 24.04 and later"

    AppArmor can block BitBake from using unprivileged user namespaces.
    If the build stops with `User namespaces are not usable by BitBake`,
    check the current setting.

    ```sh
    sysctl kernel.apparmor_restrict_unprivileged_userns
    ```

    If the value is `1`, you can temporarily lift the restriction and retry
    the build. This reduces protection against kernel exploits for **all
    users and applications on the host**. For a permanent setup, use a
    [dedicated AppArmor profile][ubuntu-userns] that grants BitBake the
    `userns` permission.

    ```sh
    sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0
    ```

    Restore the restriction after the build, even if it fails.

    ```sh
    sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=1
    ```

### Verify the build tools

Compare the installed versions with the [Yocto Project 6.0 minimums][versions].

| Tool | Minimum version | Version check |
| --- | --- | --- |
| Git | 1.8.3.1 | `git --version` |
| tar | 1.28 | `tar --version` |
| Python | 3.9.0 | `python3 --version` |
| GNU Make | 4.0 | `make --version` |
| GCC | 10.1 | `gcc --version` |

If Git, tar, Python, or Make is too old, use the Yocto `buildtools`
package. If GCC is too old, use `buildtools-extended`. Check the versions
again in the shell you will use for the build.

[yocto]: https://docs.yoctoproject.org/wrynose/ref-manual/system-requirements.html
[packages]: https://docs.yoctoproject.org/wrynose/ref-manual/system-requirements.html#required-packages-for-the-build-host
[versions]: https://docs.yoctoproject.org/wrynose/ref-manual/system-requirements.html#required-git-tar-python-make-and-gcc-versions
[ubuntu-userns]: https://documentation.ubuntu.com/release-notes/24.04/#unprivileged-user-namespace-restrictions
