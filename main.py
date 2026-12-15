"""Write one reusable same-face AI image formula to /output/entry.txt."""

import os

FACE_LOCK = (
    "LOCK Mara Venn, 34: long oval face, high cheekbones, wide-set almond "
    "hazel eyes one eye-width apart, straight dark brows, narrow nose with "
    "slight left bump, full lower lip, mole below right mouth corner, "
    "centre-parted black jaw bob, widow's-peak hairline. Never change these."
)
STYLE_LIGHT = (
    "STYLE+LIGHT verbatim: editorial gouache, dry-brush texture, "
    "ink-navy/ochre/bone/terracotta only, soft key 45deg upper-left 4500K, "
    "teal rim right, matte skin; no gloss, neon, photorealism."
)
TEMPLATE = (
    "TEMPLATE: [LOCK]+[STYLE+LIGHT], [SCENE], [POSE default three-quarter, "
    "eyes to camera], [WARDROBE default ochre coat], [CAMERA default 85mm "
    "waist-up]; reference on, same seed. Swap only slots."
)
SCENES = (
    "SCENES: 1 dawn fish market, ledger in hand. 2 rainy tram platform, "
    "umbrella down. 3 glasshouse, pruning shears. Same face/style/light."
)
CHECKLIST = (
    "CHECK reject if: mole missing? eye spacing/brows/nose changed? "
    "bob/part changed? key not upper-left or rim not right? colours beyond "
    "the four? fingers not five, extra limbs, waxy skin, text, watermark?"
)

PARTS = [FACE_LOCK, STYLE_LIGHT, TEMPLATE, SCENES, CHECKLIST]


def build_entry() -> str:
    """Join the named formula parts, one per line."""
    return "\n".join(PARTS)


def main() -> None:
    text = build_entry()
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
