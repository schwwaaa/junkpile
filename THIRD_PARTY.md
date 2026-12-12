# Third-party software and SDKs

Junkpile's own code is MIT (see `LICENSE`). Some examples include or depend on
software from others, under its own terms. If you copy an example into an app
you ship, these are the obligations that travel with it.

| Component | Where | Included in this repo? | Licence | What you must do if you ship it |
|---|---|---|---|---|
| **p5.js** 1.11.0 | `v1/00`, `v1/01`, `v1/10`, `v1/11`, `v2/00`, `v2/01` (`src/vendor/p5.min.js`) | Yes (minified) | LGPL-2.1 | Keep p5.js as a separate file (it is), state that the app uses p5.js under the LGPL-2.1 and link to its source (https://github.com/processing/p5.js). |
| **Syphon Framework** (bundle version 5) | `wgpu/37-wgpu-syphon-sender/src-tauri/vendor/Syphon.framework` | Yes (prebuilt, macOS) | BSD 3-Clause | Reproduce its copyright notice in your app's documentation or About box: `vendor/Syphon-LICENSE.txt`. Don't use the Syphon name to endorse your app. |
| **Spout2** (SpoutDX subset) | `wgpu/38-wgpu-spout-sender/src-tauri/vendor/spout2` | Yes (source, Windows) | BSD 2-Clause | Keep the notice in each source file; reproduce it in your app's documentation when you ship a binary (`vendor/spout2/LICENSE`). |
| **NDI SDK** 6.x | `wgpu/32-wgpu-ndi-sender` (optional `ndi` feature) | **No.** Each developer installs it from ndi.video | NDI SDK licence agreement (proprietary) | Accept and follow the NDI SDK licence, including its rules for redistributing the NDI runtime and for using the NDI® name and logo. The Rust binding, `grafton-ndi`, is Apache-2.0. |
| **FFmpeg** | Recording and decoding examples (e.g. `wgpu/28`, `wgpu/30`, `wgpu/15`) | **No.** The examples run the `ffmpeg` on your PATH (or `FFMPEG_PATH`) | LGPL-2.1+ or GPL, depending on how that FFmpeg was built | If you bundle an FFmpeg binary with an app, follow the licence of that exact build: notices, source offer, and for GPL builds, GPL terms for the combined distribution. |
| **Rust crates** (Tauri, wgpu, and their dependencies) | Every `src-tauri/Cargo.toml` | Downloaded by Cargo | Mostly MIT / Apache-2.0 | Ship their licence notices with your app; `cargo about` can generate the list. |

The Syphon and Spout2 folders each have a `VENDORED.txt` saying exactly where
the files came from.
