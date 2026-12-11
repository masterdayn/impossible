# IMPOSSIBLΞ — An impossible universe, made of code

![AURELIA — screenshot of the museum](publication/assets/social.jpg)

**An experimental digital art and creative coding project by Danilo Spadaro, developed with AI assistance.**

IMPOSSIBLΞ combines nine browser experiences: procedural matter, impossible spaces, synthetic life, Chronos, a particle journey, Reality Hacker, Dream Machine, Infinite Exhibition and Experimental Physics. The nine-module original JavaScript SDK explores spatial mathematics, optics, geometry, fractals, sound, world navigation, hyperbolic geometry, fluids and particle fields. It is an experimental prototype rather than a scientific simulator or an AI model.

## Official release 1.0.3

- [Official website](https://www.danilospadaro.it/impossible/)
- [Live demo on GitHub Pages](https://masterdayn.github.io/impossible/)
- [Source repository](https://github.com/masterdayn/impossible)

## Run locally

Requires Python 3 and Node.js only for building and testing. No runtime server dependencies, API keys, package installs or CDN calls.

```sh
python publication/build_site.py
python -m http.server 8000 --directory dist
```

Open <http://localhost:8000/>. Preview builds intentionally omit absolute canonical URLs, hreflang and sitemap until the real public URL is supplied. The previous standalone immersive build remains available by running `python build.py` and opening `index.html`.

## Publish on GitHub Pages

1. Create a repository (suggested name `impossible`). Decide the visibility and license before making the code public. Upload the contents of this source package, including `.github/`, or push via Git.
2. In Settings → Pages → Build and deployment choose **GitHub Actions**. The included workflow runs all eight engine test suites and validates the static site before deployment. It builds and validates both the official site and the GitHub Pages mirror. The mirror keeps all navigation relative, uses the corresponding official URL in canonical and hreflang metadata, and does not emit a duplicate sitemap.
3. Push to `main` or run the workflow manually. Open the deployment link in Actions. If you use a custom domain, set it in GitHub Pages and configure DNS before redeploying.
4. Submit only the official Aruba `sitemap.xml` in Google Search Console and Bing Webmaster Tools after domain verification. Inspect the live pages and the origin-level `/robots.txt`.

Clone the existing repository:

```sh
git clone https://github.com/masterdayn/impossible.git
cd impossible
git pull --ff-only
```

## Static hosting / Aruba

```sh
python publication/build_site.py --base-url https://www.danilospadaro.it/impossible/ --repo-url https://github.com/masterdayn/impossible
python publication/test_site.py --base-url https://www.danilospadaro.it/impossible/
```

Upload **the contents of `dist/`**, including directories, not only index.html. Use one primary production URL to avoid duplicates; if mirroring, redirect or canonicalize the mirror to the primary site instead of publishing both as independent canonical sites. The GitHub Pages workflow now uses the official Aruba URL for canonical metadata. For a project hosted in a subdirectory, robots.txt is effective only at the origin root; coordinate rules with the host/domain owner.

## International discovery

40 static pages (four language homepages + 36 experiment pages), native HTML, real links, title and description per locale, reciprocal hreflang, x-default English, canonical URLs, JSON-LD, Open Graph, sitemap, robots.txt, and an optional llms.txt human/agent reading guide. The interactive canvas route has noindex,follow to avoid duplicate indexing. Search crawlers are allowed, while GPTBot training is blocked by default at the origin where this robots.txt applies; use `--allow-training` to opt in. No guarantee of search ranking, inclusion in AI answers, or llms.txt consumption.

## Source and tests

- `publication/`: localized editorial content and static generator.
- `sdk/`: original reusable mathematical and graphical libraries. See [SDK documentation](SDK.md).
- `i18n/`: four-language catalog and runtime.
- `tests/`: eight engine/localization test suites.
- `index.source.html` and `build.py`: original modular experience, bundled into a single HTML file.

```sh
for f in tests/*.test.js; do node "$f" || exit 1; done
python publication/build_site.py --base-url https://example.com/impossible/
python publication/test_site.py --base-url https://example.com/impossible/
```

## License and contributing

No open-source license has been selected yet. Publication of source alone is not permission to reuse or redistribute it. The owner should review rights and choose an explicit license before inviting reuse or contributions. The earlier research references are documented in SDK.md; they are references, not bundled dependencies. Report issues through the repository.

## Limitations

WebGL and video/audio support vary by browser. Some renderers use Canvas/CPU and simulations are artistic approximations. The language catalog preserves some artistic names and technical text. Documentation is currently in English. No analytics, credentials or external tracking were added by this release.
