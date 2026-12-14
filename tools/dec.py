import json,glob,base64,io,re,sys
from PIL import Image
D="/root/.claude/projects/-home-claude-hamza-shorts/09d731a1-303d-5ff7-b342-fefa5223f45f/tool-results/"
got={}
for f in glob.glob(D+"*javascript_tool*.txt"):
    try: t=json.load(open(f))[0]["text"]
    except Exception: continue
    for m in re.finditer(r'PH\|(\w+)\|0\|1\|(data:image/webp;base64,[A-Za-z0-9+/=]+)\|END', t):
        k,d=m.group(1),m.group(2)
        im=Image.open(io.BytesIO(base64.b64decode(d.split(",",1)[1]))).convert("RGB")
        im.save(f"photos/hs_2026-12-14_{k}.jpg",quality=95); got[k]=im.size
print(len(got)); print(sorted(got.items()))
