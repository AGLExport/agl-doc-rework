---
template: subsection.html
---

## Download the AGL source code

Use Repo to download the Git repositories that make up AGL. The
AGL manifest tells Repo which repositories and revisions
to fetch, including the Yocto Project layers used to build the image.

### Create a workspace and install Repo

1. In a Bash shell, set `AGL_TOP` to the directory that will hold your AGL
   checkouts. Create a directory for the Repo launcher and add it to your
   search path.

    ```sh
    export AGL_TOP="$HOME/AGL"
    export PATH="$HOME/bin:$PATH"
    mkdir -p "$AGL_TOP" "$HOME/bin"
    ```

    To keep these settings in new Bash sessions, add the two `export`
    lines to `~/.bashrc` once.

2. If `command -v repo` finds no installed launcher, download it and make
   it executable.

    ```sh
    curl -fL https://storage.googleapis.com/git-repo-downloads/repo -o "$HOME/bin/repo"
    chmod +x "$HOME/bin/repo"
    ```

### Choose a branch and download the source

Use a separate directory for each checkout. Choose one of the following
examples and run it in the same shell.

#### Development branch

Use `master` to try changes under active development. The build examples
in this guide use this branch.

```sh
export AGL_SOURCE="$AGL_TOP/master"
mkdir -p "$AGL_SOURCE"
cd "$AGL_SOURCE"
repo init -b master -u https://gerrit.automotivelinux.org/gerrit/AGL/AGL-repo
repo sync
```

#### Stable release branch

Use a stable branch such as `vimba` to follow maintenance updates for a
release series.

```sh
export AGL_SOURCE="$AGL_TOP/vimba"
mkdir -p "$AGL_SOURCE"
cd "$AGL_SOURCE"
repo init -b vimba -u https://gerrit.automotivelinux.org/gerrit/AGL/AGL-repo
repo sync
```

For a specific release, use its named manifest in a fresh checkout.
For example, to reproduce [Vibrant Vimba 22.0.0][vimba-release], run

```sh
export AGL_SOURCE="$AGL_TOP/vimba-22.0.0"
mkdir -p "$AGL_SOURCE"
cd "$AGL_SOURCE"
repo init -b master -m vimba_22.0.0.xml -u https://gerrit.automotivelinux.org/gerrit/AGL/AGL-repo
repo sync
```

### Verify the checkout

After `repo sync` completes successfully, check that the AGL setup script
is present and list the downloaded projects.

```sh
$tree -L 1
.
├── bsp
├── external
├── meta-agl
├── meta-agl-demo
└── meta-agl-devel
```

Keep `AGL_SOURCE` set to this checkout when you initialize the build
environment. If you open another shell, set it again to the directory
you selected above.

[vimba-release]: https://www.automotivelinux.org/blog/automotive-grade-linux-announces-vibrant-vimba-v22-0-0/
