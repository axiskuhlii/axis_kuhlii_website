# Axis Kuhlii Website & OTA Feed (`axis_kuhlii_website`)

Official static web portal and verified OTA metadata feed for **Axis Kuhlii OS** (`https://github.com/axiskuhlii`), built for **GitHub Pages** without external JavaScript build dependencies.

## Layout

- `index.html`, `styles.css`, `app.js`: Static portal featuring `Josefin Sans` + `Inter` (OFL-1.1) typography, official Bawean Deer SVGs, dark/light theme switching, and dynamic `./ota/devices.json` rendering.
- `assets/`: Official brand SVGs (`CC BY-ND 4.0`) and bundled OFL-1.1 fonts.
- `ota/devices.json`: Supported and bring-up device directory.
- `ota/schema/ota_device.schema.json`: Strict JSON schema aligned with `KuhliiUpdater`.
- `ota/validate_ota.py`: Host & CI validator enforcing HTTPS URLs, 64-char SHA-256 digests, and rejecting `test-keys`.
- `.github/workflows/pages.yml`: Automated OTA validation and GitHub Pages deployment workflow.

## Local Preview & Validation

```bash
python3 ota/validate_ota.py
python3 -m http.server 8080
```

## License

- Website code and scripts: **Apache License 2.0** ([LICENSE](LICENSE)).
- Brand SVGs (`assets/*.svg`): **CC BY-ND 4.0** subject to official brand guidelines.
- Fonts (`assets/fonts/`): **SIL OFL-1.1**.
