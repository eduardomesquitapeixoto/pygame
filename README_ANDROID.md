# Drag Fighter — Android / APK project

This is the Android-oriented Kivy edition of the fan-made Drag Fighter prototype.
It uses original procedural graphics and touch controls; no official show artwork,
music, logos, or photographs are included.

## Build an APK (Linux or WSL2)

Install system dependencies first (Ubuntu example):

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip \
  python3-venv build-essential autoconf libtool pkg-config \
  zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo6 \
  cmake libffi-dev libssl-dev
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install buildozer cython
```

From this folder:

```bash
buildozer android debug
```

The first build downloads Android SDK/NDK and can take a while. The APK is normally
created under `bin/`, with a name similar to `dragfighter-1.0.0-arm64-v8a_armeabi-v7a-debug.apk`.

To install on a connected Android device with USB debugging:

```bash
buildozer android debug deploy run
```

## Controls

Touch the on-screen buttons. The left cluster controls Player 1. The right cluster
is Player 2 (in local versus mode); in CPU mode, the CPU controls the opponent.

## Important

This archive is an APK-ready source project, **not a precompiled APK**. APK compilation
requires Android SDK/NDK downloads and a Linux/WSL build environment. The current
execution environment does not have Buildozer or the Android SDK installed, so it
cannot truthfully provide a compiled APK binary from here.
