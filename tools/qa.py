import subprocess, sys, json
from PIL import Image, ImageDraw
for f in sys.argv[1:]:
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    ts=[0.1,d*0.25,d*0.5,d*0.75,d-1]; ims=[]
    for i,t in enumerate(ts):
        subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(t),"-i",f,"-frames:v","1","-vf","scale=360:640",f"/tmp/qa_{i}.png"],check=True)
        ims.append(Image.open(f"/tmp/qa_{i}.png").convert("RGB"))
    sh=Image.new("RGB",(360*5,640)); dr=ImageDraw.Draw(sh)
    for i,im in enumerate(ims):
        sh.paste(im,(i*360,0)); dr.line((i*360,250/3,i*360+359,250/3),fill=(255,0,0)); dr.line((i*360,500,i*360+359,500),fill=(255,0,0)); dr.line((i*360+310,0,i*360+310,640),fill=(255,0,0))
    name=f.split('/')[-1][:-4]; sh.save(f"qa/sheet_{name}.jpg")
    st=subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height,r_frame_rate,sample_rate,bit_rate","-of","json",f]).decode()
    vol=subprocess.run(["ffmpeg","-i",f,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    mv=[l for l in vol.splitlines() if "mean_volume" in l or "max_volume" in l]
    print(name, round(d,1), "s", [(s["codec_name"],s.get("width"),s.get("sample_rate")) for s in json.loads(st)["streams"]], [m.split("]")[1] for m in mv])
