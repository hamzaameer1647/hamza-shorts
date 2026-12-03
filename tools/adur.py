import sys, make, content
from kokoro_onnx import Kokoro
k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
for v in content.VIDEOS:
    if sys.argv[1:] and v["id"] not in sys.argv[1:]: continue
    sp = v.get("speed", make.VOICE_SPEED)
    ds = [make.scene_audio(k, sc, sp, i == 0)[1] for i, sc in enumerate(v["scenes"])]
    nw = sum(len(sc.get("say", "").split()) for sc in v["scenes"])
    print(v["id"], round(sum(ds), 1), "s", round(nw / sum(ds), 2), "words/s", [round(d, 1) for d in ds], flush=True)
