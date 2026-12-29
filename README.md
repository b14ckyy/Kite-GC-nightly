# Kite Ground Control — nightly builds

Automatic builds of the `development` branch of [Kite Ground Control](https://github.com/b14ckyy/Kite-GC),
one release per night that the branch has new commits. The newest ten are kept.

**These builds are untested.** Features can be unfinished or broken. Use them to try what is coming, not
to fly. Released versions are on the [Kite-GC release page](https://github.com/b14ckyy/Kite-GC/releases).

## What you get

Portable builds for Windows (x64) and Linux (x64, arm64): unpack and run. A portable build keeps its
data in a `data` folder next to the program, so it does not touch an installed Kite. Do not copy a
flight database from a nightly back into a released version: a newer build can change it so that the
release no longer opens it.

There are no installers and no macOS or Android builds here.

## Where things belong

This repository holds no source code, only the workflow that builds and publishes. Bugs, ideas and pull
requests go to [b14ckyy/Kite-GC](https://github.com/b14ckyy/Kite-GC). When you report a bug found in a
nightly, name the release (its tag carries the date and the commit).

Documentation: <https://b14ckyy.github.io/Kite-GC/>
