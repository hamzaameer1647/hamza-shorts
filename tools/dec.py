import json,sys,glob,base64,io,os
from PIL import Image
D="/root/.claude/projects/-home-claude-hamza-shorts/c2a637e0-ce41-5ff7-97a0-ea6d4fc41031/tool-results/"
parts={}
for f in glob.glob(D+"*javascript_tool*.txt"):
    try: t=json.load(open(f))[0]["text"]
    except Exception: continue
    try: t=json.JSONDecoder().raw_decode(t)[0] if t.startswith('"') else t
    except Exception: continue
    if not t.startswith("PH|"): continue
    _,k,p,n,data=t.split("|",4); data=data.split("|")[0]; parts.setdefault(k,{})[int(p)]=(int(n),data)
for k,ps in parts.items():
    n=list(ps.values())[0][0]
    if len(ps)<n: print("incomplete",k); continue
    d="".join(ps[i][1] for i in range(n)); b=base64.b64decode(d.split(",",1)[1])
    im=Image.open(io.BytesIO(b)).convert("RGB"); out=f"photos/hs_2026-12-07_{k}.jpg"
    if not os.path.exists(out): im.save(out,quality=95); print("saved",k,im.size)
