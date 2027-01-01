# Kite Ground Control — nightly and pre-release builds

Automatic builds of [Kite Ground Control](https://github.com/b14ckyy/Kite-GC), one release per night that
a branch has new commits. The newest ten of each kind are kept.

- **Pre-release build** (marked *Latest*, tag `rc-…`): the release line, which is the last release
  candidate plus the fixes merged since. Take this one to check a fix before the next release.
- **Nightly** (marked *Pre-release*, tag `nightly-…`): the `development` branch with the features of the
  version after that. Features can be unfinished or broken.

**These builds are not smoke-tested.** Use them to try what is coming, not to fly. Released versions are
on the [Kite-GC release page](https://github.com/b14ckyy/Kite-GC/releases).

## What you get

Portable builds for Windows (x64) and Linux (x64, arm64): unpack and run. A portable build keeps its
data in a `data` folder next to the program, so it does not touch an installed Kite. Do not copy a
flight database from one of these builds back into a released version: a newer build can change it so
that the release no longer opens it.

There are no installers and no macOS or Android builds here.

## Where things belong

This repository holds no source code, only the workflow that builds and publishes. Bugs, ideas and pull
requests go to [b14ckyy/Kite-GC](https://github.com/b14ckyy/Kite-GC). When you report a bug found in a
build from here, name the release (its tag carries the date and the commit): a pre-release build shows
the same version number in the program as the release candidate before it.

Documentation: <https://b14ckyy.github.io/Kite-GC/>
