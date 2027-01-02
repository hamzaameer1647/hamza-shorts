import json, content, make
D = content.DATE
M = {
 "01_Career_Fake_Job_Offer_AI_Check": ("Fake job offer? AI se 1 minute mein check karo #Shorts",
  "Kya aap ko kabhi aisa job offer aaya? Comment mein likho!\n\nFake job offer ko AI se kaise pehchanein: 1) Poora message copy karo aur ChatGPT ya Gemini mein daalo (apna phone number aur pata hata do). 2) Prompt likho: \"is job offer mein fraud ke nishaan batao, aur mujhe kya poochhna chahiye\". 3 bade nishaan: pehle registration ya joining fees maangna (asli company naukri dene ke paise nahi leti); bina interview ke seedha offer aur kaam ke hisaab se bahut zyada salary; \"aaj hi paise bharo\" wala dabaav, ya OTP aur bank details maangna. Aakhir mein company ki asli website dekho aur wahan ke number par khud call karo. AI sirf madad hai, faisla aap ka. India aur Pakistan dono ke job dhoondhne walon ke liye.\n\n#Shorts #FakeJob #JobAlert #AIForCareer #ChatGPT"),
 "02_Business_Balloon_Decoration": ("Ghar se balloon decoration business kaise shuru karein #Shorts",
  "Aap balloons kis rang ke lagaoge? Comment karo!\n\nChhota business idea, kam paise mein: ghar se balloon decoration (birthday party ki sajawat). 5 step: 1) Saman - balloons, haath wala pump, tape, ribbon aur dhaaga. 2) YouTube ke free videos se arch aur garland banana seekho, ghar par practice karo. 3) Pehle apne ghar ya rishtedaron ka birthday sajao aur achhi photos lo. 4) WhatsApp status aur Instagram par photos daalo, paas ki cake ki dukaan se bhi baat karo. 5) Saman aur mehnat jod kar rate pehle tay karo, thoda advance lo. Phoote balloon chhote bachchon se door rakho. Kamai ki koi guarantee nahi.\n\n#Shorts #BusinessIdeas #BalloonDecoration #GharBaitheKamai #SmallBusiness"),
 "03_Travel_Day21_Singapore": ("Day 21: Singapore - Merlion, Supertrees, Jewel Changi #Shorts",
  "Day 22 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 21: Singapore. Marina Bay ka Merlion (aadha sher, aadhi machhli - Singapore ki pehchaan), Gardens by the Bay ke Supertrees (oonche lohe ke ped jin par asli paudhe ugte hain, raat ko roshni), Changi Airport ke Jewel mein duniya ka sabse ooncha indoor jharna (40 metre), Little India ki rang birangi galiyan aur desi khana, Singapore Botanic Gardens (UNESCO World Heritage, entry free), aur Sentosa taapu (beaches, cable car, parks).\n\n#Shorts #Singapore #RozEkMulk #Travel #MarinaBay"),
 "04_Trending_Google_Photos_Recap_2026": ("Google Photos Recap 2026: apne saal ka video kaise dekhein #Shorts",
  "Aap ke 2026 ki sabse achhi photo kaunsi hai? Comment karo!\n\nGoogle Photos Recap 2026 (Google ke mutaabik 7 December 2026 se duniya bhar mein rollout, Android aur iPhone): Google Photos app kholo aur upar Memories carousel mein ya Collections tab mein Recap dekho. Is mein saal ki ginti hai - kitne pal, kitni selfies, aur sabse zyada kis ki photo li. Edit dabao: koi photo badlo ya koi pal hatao. Gemini features chaalu hon to AI mazedaar captions bhi likhta hai, par ye sirf kuch deshon mein hai. Recap aap ki Google Photos library (backup) se banta hai, app update rakho.\n\n#Shorts #GooglePhotos #Recap2026 #TechTips #AI"),
 "05_AITools_Day17_Gemini_Guided_Learning": ("Day 17: Gemini Guided Learning - AI se samajh kar padho, free #Shorts",
  "Aap Guided Learning se kaunsa topic samjhoge? Comment karo!\n\n30 Din 30 AI Tools - Day 17: Gemini ka Guided Learning (Beebom aur FoneArena ke mutaabik sab Gemini users ke liye free). 1) Gemini app ya website kholo, Tools mein Guided Learning chuno. 2) Apna sawal likho, jaise \"photosynthesis samjhao\". Ye seedha jawab nahi deta: chhote steps mein samjhata hai aur beech mein aap se sawal poochhta hai. Zaroorat ho to diagram, video aur chhota quiz bhi dikhata hai. Dhyaan rahe: AI galti kar sakta hai, kitaab se zaroor milao.\n\n#Shorts #FreeAITools #AIForStudents #Gemini #30Din30AITools"),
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
