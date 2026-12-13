"""Generate independent ANKS variants from FM1 Open V14."""
import argparse
import pathlib
import shutil
import re
PROFILES = {
  "IMPACT": [
    [
      "IRON PRESS",
      160,
      36,
      6,
      0,
      "DR(100), FM(METAL,LEAD,80,0,1), FM(SUB_BASS,BASS,70,0,0)"
    ],
    [
      "BROKEN STEEL",
      148,
      38,
      7,
      1,
      "DR(96), FM(METAL,STAB,80,1,1), PS(1,ARP,55,0,1)"
    ]
  ],
  "CORROSION": [
    [
      "ACID SCAR",
      130,
      36,
      6,
      1,
      "AC(1,BASS,48,0,0), FM(METAL,STAB,70,0,1), FM(SUB_BASS,BASS,65,0,0)"
    ],
    [
      "BLACK CURRENT",
      128,
      38,
      7,
      4,
      "FM(ROUND_BASS,BASS,96,0,0), AC(2,ARP,35,0,1), PS(1,STAB,55,0,0)"
    ]
  ],
  "ABYSS": [
    [
      "DEEP PRESSURE",
      72,
      36,
      6,
      2,
      "FM(WARM_PAD,PAD,74,7,2), FM(METAL,LEAD,48,5,5), PL(2,LEAD,55,6,4)"
    ],
    [
      "VOID SIGNAL",
      60,
      38,
      7,
      3,
      "FM(STRINGS,PAD,70,7,3), FM(REED,PAD,60,6,4), FM(BELL,LEAD,45,7,5)"
    ]
  ]
}
def transform(s, mode):
    marker = 'static const struct scene scenes[GROOVE_FACTORY_PROJECTS] = {'
    a = s.index(marker) + len(marker)
    b = s.index('\n};', a)
    rows = []
    for i in range(16):
        name,bpm,root,rhythm,motif,parts = PROFILES[mode][i%2]
        name = name[:9] + f' {i+1:02d}'
        rows.append(f'    {{"{name}", {bpm+(i//2)*2},{root},1,0,{rhythm},{motif},3, {78 if mode=="ABYSS" else 40},1,30,65, {{{parts}}}}}')
    s = s[:a] + '\n' + ',\n'.join(rows) + s[b:]
    s,n = re.subn(r'return s->root \+ progression\[s->minor \+ 2\*\(s->motif & 1U\)\]\[bar\];', 'return s->root + (bar == 3 ? 1U : 0U);',s)
    if n != 1:
        raise ValueError('Unexpected V14 bar_root')
    s = s.replace('static const uint8_t progression[4][4] = {{0,7,9,5},{0,8,3,10},{0,9,2,7},{0,5,8,7}};', '')
    return s.replace('i == 7 || i == 11 ? 7U : 0U', 'i == 7 || i == 11 ? 6U : 0U')
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=pathlib.Path)
    parser.add_argument('output', type=pathlib.Path)
    args = parser.parse_args()
    src, out = args.source.resolve(), args.output.resolve()
    if out == src or src in out.parents:
        raise SystemExit('Output must be outside source tree')
    original = (src/'app/presets.c').read_text(encoding='utf-8')
    for mode in PROFILES:
        if (out/('ANKS-'+mode)).exists():
            raise SystemExit('Output already exists: '+mode)
    transformed = {mode:transform(original, mode) for mode in PROFILES}
    for mode, source in transformed.items():
        dst = out/('ANKS-'+mode)
        shutil.copytree(src,dst,ignore=shutil.ignore_patterns('.git','build'))
        (dst/'app/presets.c').write_text(source,encoding='utf-8')
        print(dst)
if __name__ == '__main__':
    main()
