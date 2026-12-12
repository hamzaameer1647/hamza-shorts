import json,glob,base64,io,re
from PIL import Image
D="/root/.claude/projects/-home-claude-hamza-shorts/afd204f3-625f-59f5-a002-22296ef3fb77/tool-results/"
got=set()
for f in glob.glob(D+"*javascript_tool*.txt"):
    try: t=json.load(open(f))[0]["text"]
    except Exception: continue
    for m in re.finditer(r'PH\|(\w+)\|0\|1\|(data:image/webp;base64,[A-Za-z0-9+/=]+)\|END', t):
        k,d=m.group(1),m.group(2)
        im=Image.open(io.BytesIO(base64.b64decode(d.split(",",1)[1]))).convert("RGB")
        im.save(f"photos/hs_2026-12-12_{k}.jpg",quality=95); got.add(k)
print(sorted(got), len(got))
