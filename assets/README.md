# Project artwork

These images were generated with the built-in image generation tool on 22 October 2026 for Useful Irrationality. The identity uses a charcoal open circle and a displaced terracotta square.

| File | Format | Size | Use |
|---|---|---|---|
| [logo.png](logo.png) | Transparent PNG | 1254 by 1254 | Project symbol and plugin icon |
| [github-banner.jpg](github-banner.jpg) | Opaque JPEG | 1280 by 640 | README header and GitHub social preview |

The banner is about 99 KB. Its dimensions and file size meet [GitHub's social preview guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview).

Both READMEs reference the banner. To set the repository link preview, open the repository's **Settings**, find **Social preview**, choose **Edit**, and upload `github-banner.jpg`. Committing the image does not set this repository option automatically.

`logo.png` is the canonical icon. `tools/build.py` copies it to `plugins/useful-irrationality/assets/logo.png`. The manifest uses that copy for both `logo` and `composerIcon`. The validator checks both paths and byte synchronization.

The GitHub banner stays outside the runtime plugin.
