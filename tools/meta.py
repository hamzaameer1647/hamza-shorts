import json, content, make
D = content.DATE
M = {
 "01_AI_Purane_Paper_Important_Topics": ("AI se board exam ke important topics nikalo #Shorts",
  "Aap ka sabse mushkil subject kaunsa hai? Comment mein likho!\n\nBoard exam trick: AI se purane paper ka analysis. 1) Pichhle 5 saal ke paper ki photo ya PDF ChatGPT ya Gemini ko do. 2) Likho: \"in paperon mein kaunsa topic kitni baar aaya, sabse zyada wale upar rakh kar list banao\". 3) Bolo: \"inhi topics se 5 naye sawal banao\" - khud likho, phir AI se check karwao. Dhyaan rahe: ye sirf andaaza hai, paper mein kuch bhi aa sakta hai - poora syllabus padho, bas shuruaat sahi topic se karo. India aur Pakistan dono ke students ke liye.\n\n#Shorts #BoardExam #AIseKaam #StudyTips #ChatGPT"),
 "02_Kamai_Typing_Data_Entry": ("Ghar baithe typing ka kaam: 4 galat baatein #Shorts",
  "Aap ki typing speed kitni hai? Comment karo!\n\nGhar baithe typing / data entry ka kaam - 4 galat baatein: 1) \"registration fees do, kaam milega\" - asli kaam dene wala pehle paise nahi maangta; 2) \"speed ki zaroorat nahi\" - achhi speed aur sahi spelling hi pehchaan hai, free typing test se roz practice karo; 3) \"sirf copy-paste se laakhon\" - ye mehnat ka kaam hai, kamai ki koi guarantee nahi; 4) \"kaam sirf WhatsApp group se milta hai\" - paas ke office, coaching aur dukaanon ko bhi typing aur Excel ka kaam chahiye. Bonus: Hindi ya Urdu typing bhi seekho.\n\n#Shorts #GharBaitheKamai #OnlineKamai #TypingJob #DataEntry"),
 "03_Travel_Day14_Nepal": ("Day 14: Nepal - Everest, Pokhara, Chitwan #Shorts",
  "Day 15 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 14: Nepal. Mount Everest (8849 m, duniya ki sabse oonchi choti), Kathmandu ka Boudhanath Stupa (duniya ke sabse bade stupas mein se ek, UNESCO), Bhaktapur Durbar Square (lakdi ki nakkaashi wale purane mahal), Pokhara ki Phewa jheel (saamne Machhapuchhre aur barfile pahaad) aur Chitwan National Park (jeep safari mein ek seeng wala gainda, kismat ho to baagh).\n\n#Shorts #Nepal #RozEkMulk #Travel #Everest"),
 "04_Trending_Canva_Cora_AI": ("Canva Cora AI aa gaya: ek line se poora design, free #Shorts",
  "Aap Cora se sabse pehle kya banaoge? Comment karo!\n\nCanva ne 8 December 2026 ko naya AI design agent \"Cora\" launch kiya. Ek chat se presentation, poster, social media post aur website tak; ek brief se poora set (jaise dukaan ka menu, business card aur website); sab kuch editable (sirf ek headline ya photo badlo); website ya PDF se Brand Kit. Free aur Pro dono users ko rollout ho raha hai - India pehli lehar mein hai; rollout global hai aur dheere dheere sab accounts tak aa raha hai (Pakistan mein bhi Canva app update karke home screen ka left sidebar dekho). Free plan par use ki limit hai. Sources: 9to5Mac, Gizbot.\n\n#Shorts #CanvaAI #CanvaCora #FreeAITools #AINews"),
 "05_AITools_Day10_Adobe_Enhance_Speech": ("Day 10: Adobe Enhance Speech - phone ki awaaz saaf, free #Shorts",
  "Aap kis cheez ki recording karte ho? Comment karo!\n\n30 Din 30 AI Tools - Day 10: Adobe Podcast Enhance Speech. Browser mein Adobe Podcast ki website kholo, Enhance Speech chuno, apni audio file (phone ki voice recording, MP3, WAV) daalo - AI peeche ka shor aur goonj kam karta hai, phir saaf file download karo. Free Adobe account kaafi hai; free mein roz ki limit hai aur video file wala option paid (Premium/Firefly Pro) hai. Reels voice-over, online class aur YouTube ke liye kaam ka. Bahut kharaab recording poori tarah theek nahi hoti.\n\n#Shorts #FreeAITools #AdobePodcast #VoiceOver #30Din30AITools"),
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
