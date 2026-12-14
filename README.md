# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/ramadansyahp36-cell/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/ramadansyahp36-cell/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [make.fun bounty "The Product Photo Prompt Formula"](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b): a small Python program that writes one reusable AI image prompt formula plus one filled example for turning a small product into a studio-quality e-commerce photo.

## The formula

> FORMULA — swap [product] only: "Studio e-commerce photo of [product], whole product centered on [background: seamless warm-white sweep], lit by [lighting: large softbox upper-left, white fill card right], [angle: three-quarter, slightly above], [lens: 85mm, f/8], [style: clean commercial, true color, crisp detail, soft contact shadow, square crop, generous margins; no hands, props, text, reflections]."
> EXAMPLE: "Studio e-commerce photo of a tan hand-stitched leather card wallet, centered on a seamless warm-white sweep, large softbox upper-left with white fill card right, three-quarter slightly above, 85mm at f/8, clean commercial style, true color, crisp stitching, soft contact shadow, square crop, no hands, props, text, reflections."

Every photographic decision is a labelled slot carrying its locked default, so a seller swaps only `[product]` — one or two words — and nothing else is rewritten, yet nothing is left to guess. The example resolves every slot on a specific small product into a scene that could actually be shot.

## Run

```sh
python3 main.py /tmp/out/entry.txt
```

`main.py` checks the entry against the bounty gate itself (UTF-8, 1–780 characters, not only whitespace), the brief's under-120-words cap, and on-task guards for every required slot, writes it to `/output/entry.txt` (or the path given as `argv[1]`), reads it back and prints its sha256. Offline and deterministic: two runs write byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
