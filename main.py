# How to Make Madam Moiselle Perfume: writes one DIY recipe to entry.txt.
import os

RECIPE = "Mix 25ml 190pf ethanol. Add drops: Top (orange 4, mandarin 4, bergamot 3, orange blossom 2); Heart (Turkish rose 3, jasmine 3, ylang 2, mimosa 2); Base (patchouli 4, white musk 3, vanilla 3, vetiver 2, tonka 2, opoponax 2). Age 4wks dark. Madam Moiselle. Flammable, test skin."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'entry.txt')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(RECIPE)

if __name__ == '__main__':
    main()
