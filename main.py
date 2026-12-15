import os
LINE = """LOCK Mara Venn, 34: long oval face, high cheekbones, wide-set almond hazel eyes one eye-width apart, straight dark brows, narrow nose with slight left bump, full lower lip, mole below right mouth corner, centre-parted black jaw bob, widow's-peak hairline. Never change age, mole or hair.
STYLE+LIGHT verbatim: editorial gouache, dry-brush texture, ink-navy/ochre/bone/terracotta only, soft key 45deg upper-left 4500K, teal rim right, deep soft shadows, matte skin; no gloss, neon, photorealism.
TEMPLATE: [LOCK]+[STYLE+LIGHT], [SCENE], [POSE default three-quarter, eyes to camera], [WARDROBE default ochre coat], [CAMERA default 85mm waist-up]; character reference on, same seed family. Swap only slots.
SCENES: 1 dawn fish market, ledger in hand. 2 rainy tram platform, umbrella lowered. 3 glasshouse, pruning shears. Same face/style/light.
CHECK reject on any fail: mole present? eye spacing/brows/nose same? bob/part same? key upper-left, rim right? four colours only? five fingers, no extra limbs, waxy skin, text, watermark?"""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE))
