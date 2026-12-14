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

## Automated iOS build

The `ReChord iOS build` GitHub Actions workflow runs on iOS-related pull requests or by manual dispatch. It checks out the pinned submodule, applies ReChord-specific app and App Group identifiers in the temporary CI workspace, runs the Swift package tests, compiles the iOS app and extensions, and uploads an ad-hoc-signed sideloading preview IPA as the `ReChord-iOS-preview` artifact (14-day retention). The identity preparation does not rewrite the upstream submodule commit.

To build locally, clone with submodules, then run `python3 ios/prepare-rechord.py` before opening `ios/BitChord-iOS/BitChord.xcworkspace`. The script changes only the local submodule working tree. The app's Xcode scheme and internal product filename remain named `BitChord` upstream; the installed app display name and bundle identifiers are set to ReChord.

## Porting status and release warning

The workflow is a build pipeline, not proof of feature parity. It currently packages the existing BitChord iOS implementation with ReChord branding. ReChord-specific Android features—including the current DAC/bit-perfect path, local library changes, downloads behavior, and Vinyl/Poster skins—still need a native Swift implementation and tests. Do not describe the preview as a complete ReChord iOS release. A successful CI build proves compilation and package tests only; physical iPhone/iPad playback, background audio, USB DAC behavior, and installation still require device testing. App Store distribution also requires Apple's review and signing process.
