import json,glob,base64,io,re
from PIL import Image
D="/root/.claude/projects/-home-claude-hamza-shorts/3f97dc34-ebd0-50f4-ae30-a4e56329a402/tool-results/"
got={}
for f in glob.glob(D+"*javascript_tool*.txt"):
    try: t=json.load(open(f))[0]["text"]
    except Exception: continue
    for m in re.finditer(r'PH\|(\w+)\|0\|1\|(data:image/webp;base64,[A-Za-z0-9+/=]+)\|END', t):
        k,d=m.group(1),m.group(2)
        im=Image.open(io.BytesIO(base64.b64decode(d.split(",",1)[1]))).convert("RGB")
        im.save(f"photos/hs_2026-12-19_{k}.jpg",quality=95); got[k]=im.size
print(len(got)); print(sorted(got.items()))
