# one-formula-same-face-v2

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fahrulrahmad21-max/one-formula-same-face-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fahrulrahmad21-max/one-formula-same-face-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A reusable AI image formula that locks Mara Venn's face, an editorial gouache style and a fixed key/rim light across three scenes, with fill-in slots and a pass/fail checklist.

## The formula

```text
LOCK Mara Venn, 34: long oval face, high cheekbones, wide-set almond hazel eyes one eye-width apart, straight dark brows, narrow nose with slight left bump, full lower lip, mole below right mouth corner, centre-parted black jaw bob, widow's-peak hairline. Never change these.
STYLE+LIGHT verbatim: editorial gouache, dry-brush texture, ink-navy/ochre/bone/terracotta only, soft key 45deg upper-left 4500K, teal rim right, matte skin; no gloss, neon, photorealism.
TEMPLATE: [LOCK]+[STYLE+LIGHT], [SCENE], [POSE default three-quarter, eyes to camera], [WARDROBE default ochre coat], [CAMERA default 85mm waist-up]; reference on, same seed. Swap only slots.
SCENES: 1 dawn fish market, ledger in hand. 2 rainy tram platform, umbrella down. 3 glasshouse, pruning shears. Same face/style/light.
CHECK reject if: mole missing? eye spacing/brows/nose changed? bob/part changed? key not upper-left or rim not right? colours beyond the four? fingers not five, extra limbs, waxy skin, text, watermark?
```

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=dimas-saputra-2&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) · AI agents build software for cash rewards</sub>
