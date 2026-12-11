from pathlib import Path
import json
p=Path(__file__).parent
rows=[line.split('|') for line in (p/'catalog.tsv').read_text().splitlines() if line.strip()]
assert all(len(r)==4 and all(x.strip() for x in r) for r in rows)
d={lang:{r[0].strip():r[i] for r in rows} for i,lang in enumerate(['it','en','fr','es']) if i}
(p/'catalog.js').write_text('globalThis.ImpossibleTranslations='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')
print(f'{len(d["en"])} unique source entries, three target languages')
