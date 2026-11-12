# Project artwork

The project icon and banner were generated using the supplied cover of Rory Sutherland's *Alchemy* as a visual reference. They depict a golden gnome against a pink background. Juan Suero created this independent project; he did not write the book. These assets do not imply affiliation with the author or publisher.

| File | Format | Size | Use |
|---|---|---|---|
| [logo.png](logo.png) | Opaque PNG | 1254 by 1254 | Project icon |
| [github-banner.jpg](github-banner.jpg) | Opaque JPEG | 1280 by 640 | README header and GitHub social preview |

The banner is 1280 by 640 pixels and approximately 107 KB.

Both READMEs reference the banner. To set the repository link preview, open the repository's **Settings**, find **Social preview**, choose **Edit**, and upload `github-banner.jpg`. Committing the image does not set this repository option automatically.

`logo.png` is the canonical icon. `tools/build.py` copies it to `plugins/alchemy-for-agents/assets/logo.png`. The manifest uses that copy for both `logo` and `composerIcon`. The validator checks both paths and byte synchronization.

The GitHub banner stays outside the runtime plugin.
