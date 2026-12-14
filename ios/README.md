# ReChord iOS port

This directory contains the native iPhone/iPad app as a Git submodule:

- Project: [BitChord for iOS](https://github.com/maanya145/BitChord-iOS)
- Pinned revision: `390b05884987c018b2efffaef535a92d9f3d9999`
- License: GPL-3.0 (see the submodule's LICENSE and third-party notices)
- Minimum OS stated by the upstream iOS project: iOS 17+

## Open and build

1. Clone this repository with submodules:
   `git clone --recurse-submodules https://github.com/clydehopia1-svg/ReChord.git`
2. If you already cloned it, run:
   `git submodule update --init --recursive`
3. On a Mac with Xcode, open:
   `ios/BitChord-iOS/BitChord.xcworkspace`
4. Select the `BitChord` scheme. For a physical device, set your own Apple development team and unique bundle identifiers for the app and its extensions, and update the matching App Group identifiers in the entitlements and shared constants before building.

## Important porting status

This is a native SwiftUI iOS starting point, not yet a feature-complete ReChord port. The upstream iOS project describes itself as following BitChord Android 1.8, while this ReChord fork has since added ReChord-specific playback, local-library, DAC, and UI work. Those changes have **not** been automatically translated into Swift. In particular, do not assume ReChord's Android bit-perfect USB DAC path, custom downloads, Vinyl/Poster skins, or other ReChord-only features are present on iOS.

The iOS project is kept as a pinned submodule so its upstream history, attribution, license, and updates remain intact. ReChord-specific parity should be implemented and tested in this repository in separate, reviewable Swift changes.

## Build verification

This change wires the iOS source into the repository; it does not claim that an IPA has been built. Xcode builds require macOS and Xcode, which are not available in this GitHub editing session. A successful build and device test are still required before treating an IPA as release-ready.
