import json, content, make
D = content.DATE
M = {
 "01_Career_AI_Cover_Letter": ("AI se cover letter 1 minute mein: job apply trick #Shorts",
  "Aap kis job ke liye apply kar rahe ho? Comment mein likho!\n\nAI se cover letter 1 minute mein: free AI chatbot (ChatGPT ya Gemini) ko job ad aur apni CV do (phone number aur pata pehle hata do). Prompt likho: \"is job ke liye 150 words ka cover letter likho, simple English mein, sirf meri CV ki baatein\". Pehli line apni banao: company ka naam aur ye job kyun chahiye. Jo skill aap mein nahi hai, wo letter se hata do - interview mein wahi poocha jaayega.\n\n#Shorts #AIseJob #CoverLetter #ChatGPT #JobTips"),
 "02_Business_Ghar_Ka_Achaar": ("Ghar se achaar ka business: 4 galat baatein #Shorts",
  "Aap ke ghar ka sabse achha achaar kaunsa hai? Comment karo!\n\nChhota business idea: ghar ka achaar (pickle). 4 galat baatein: badi factory chahiye (nahi - saaf rasoi, chhota batch), 10 flavour chahiye (nahi - 1-2 best flavour, jaise aam ya nimbu), dukaan zaroori (nahi - pehle padosiyon, office aur WhatsApp status par sample), license nahi chahiye (galat - khaane ka kaam hai to registration ki jaankari lo: India mein FSSAI, Pakistan mein apne soobe ki food authority). Har dibbe par naam aur banaane ki tareekh, sookha chammach, saaf jar. Kamai ki koi guarantee nahi - quality aur mehnat par depend karta hai.\n\n#Shorts #BusinessIdea #GharBaitheKamai #Achaar #SmallBusiness"),
 "03_Travel_Day11_Italy": ("Day 11: Italy - Colosseum, Venice, Pisa, Florence #Shorts",
  "Day 12 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 11: Italy. Rome ka Colosseum (lagbhag 2000 saal purana, 50,000 se zyada log baith sakte the), Venice - sadkon ki jagah nahrein aur naav, Pisa ki jhuki hui meenar, Florence ka Duomo (eenton ka laal gumbad, lagbhag 600 saal purana), aur Amalfi tat par Positano ke rang birange ghar.\n\n#Shorts #Italy #RozEkMulk #Travel #Venice"),
 "04_Trending_Nano_Banana_3": ("Nano Banana 3 aa gaya: photo ki koi bhi cheez badlo #Shorts",
  "Aap apni photo mein sabse pehle kya badloge? Comment karo!\n\nGoogle ka naya Nano Banana 3 (8 December 2026): Gemini app mein photo ki koi ek cheez chuno (tap, doodle ya likh kar) aur sirf wahi badlo; background transparent banao (logo, product photo); photo ko layers mein baanto (background, cheezein, text). Google ke mutaabik rollout duniya bhar mein hai aur free users ke liye bhi limit ke saath - India/Pakistan mein Gemini app update karke check karo. Sirf 18+ users. Har AI photo mein Google ka chhupa SynthID watermark hota hai.\n\n#Shorts #NanoBanana3 #Gemini #GoogleAI #FreeAI"),
 "05_AITools_Day7_Suno": ("Day 7: Suno - free AI jo ek line se gaana banaye #Shorts",
  "Aap kis ke liye gaana banaoge? Comment karo!\n\n30 Din 30 AI Tools - Day 7: Suno. suno.com ya Suno app kholo, free account banao, gaane ka idea likho (jaise \"maa ke liye birthday song, khushi wala\") aur Create dabao. Free plan: roz 50 credits jo har din naye ho jaate hain. Dhyaan rahe: free plan ke gaane sirf personal, non-commercial use ke liye hain - inhein monetize nahi kar sakte.\n\n#Shorts #FreeAITools #Suno #AIMusic #30Din30AITools"),
}
out = {}
for v in content.VIDEOS:
    t, d = M[v["id"]]
    used = []
    for sc in v["scenes"]:
        if sc["photo"] not in used: used.append(sc["photo"])
    cr = ["", "Photos (Wikimedia Commons):"]
    for p in used:
        k = p.split("_", 2)[2][:-4]; a, l, u = content.META[k]; cr.append(f"- {a} / {l} - {u}")
    d = d + "\n" + "\n".join(cr)
    assert "<" not in d and ">" not in d and len(t) <= 70, v["id"]
    out[v["id"]] = {"title": t, "desc": d}
make.check_banned([x for o in out.values() for x in o.values()])
json.dump(out, open("youtube_meta.json", "w"), ensure_ascii=False, indent=1)
with open("credits.md", "w") as f:
    f.write(f"# Photo credits {D} (Wikimedia Commons)\n\n")
    for k, (a, l, u) in content.META.items(): f.write(f"- hs_{D}_{k}.jpg: {a} / {l} - {u}\n")
print({k: len(v["title"]) for k, v in out.items()})
