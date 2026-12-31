import json, content, make
D = content.DATE
M = {
 "01_AI_Mushkil_Chapter_Aasaan": ("Mushkil chapter samajh nahi aata? Ye AI prompt likho #Shorts",
  "Aap ka sabse mushkil chapter kaunsa hai? Comment mein likho!\n\nPadhai ki AI trick: mushkil chapter aasaan banao, 3 step: 1) Chapter ka mushkil hissa copy karo ya uski photo lo, aur ChatGPT ya Gemini mein daalo. 2) Prompt likho: \"ise 10 saal ke bachche ki tarah samjhao, roz ki ek misaal ke saath\". Misaal: bijli ka current = pipe mein behta paani, voltage = paani ka dabaav, patli pipe = resistance. 3) Phir kaho \"ab mujh se 3 sawal poochho\" - jawab de paaye to chapter pakka. Dhyaan rahe: exam mein kitaab wali definition hi likho, misaal sirf samajhne ke liye hai. India aur Pakistan dono ke students ke liye.\n\n#Shorts #StudyTips #AIForStudents #ChatGPT #Padhai"),
 "02_Kamai_Subtitles_Ka_Kaam": ("Ghar baithe kamai: subtitles banane ka kaam, 5 step #Shorts",
  "Aap kis bhasha mein subtitles banaoge? Comment karo!\n\nGhar baithe online kamai ka idea: videos aur reels ke subtitles (captions) banana. 5 step: 1) Apni bhasha pakki karo - Hindi, Urdu ya English, spelling aur punctuation sahi. 2) Auto captions ya AI se pehla draft banao, phir har line khud sun kar galti theek karo. 3) 1 minute ke video par 3 chhote samples banao - yahi portfolio hai. 4) Grahak: chhote YouTubers, coaching wale, dukaanon ke reels; freelancing sites par bhi profile banao. 5) Har minute ka rate pehle tay karo. Jo kaam dene se pehle fees maange, us se door raho. Kamai ki koi guarantee nahi.\n\n#Shorts #GharBaitheKamai #OnlineKamai #Subtitles #Freelancing"),
 "03_Travel_Day20_Cambodia": ("Day 20: Cambodia - Angkor Wat, Ta Prohm, Bayon #Shorts",
  "Day 21 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 20: Cambodia, top 5 jagah: 5) Koh Rong taapu (safed ret, neela paani), 4) Tonle Sap - South East Asia ki meethe paani ki sabse badi jheel, paani par tairte gaon, 3) Phnom Penh ka Royal Palace (sunehri chhatein, aaj bhi raja ka ghar), 2) Ta Prohm (purani deewaron par pedon ki jadein), bonus: Bayon (200 se zyada patthar ke muskuraate chehre), 1) Angkor Wat - duniya ka sabse bada dharmik monument, Cambodia ke jhande par bhi.\n\n#Shorts #Cambodia #RozEkMulk #Travel #AngkorWat"),
 "04_Trending_WhatsApp_2027_Disco_Ball": ("WhatsApp New Year 2027 trick: chat mein disco ball #Shorts",
  "Aap ko disco ball dikha? Comment karo!\n\nWhatsApp ka New Year 2027 surprise: 1) Play Store ya App Store se WhatsApp update karo. 2) Kisi bhi chat mein message ko daba kar rakho aur party popper wala reaction chuno. Chat mein upar 2027 wala disco ball aata hai aur poori screen par rang birangi confetti girti hai - chat ke doosre log bhi dekhte hain. WABetaInfo, Brandsynario aur Bloom Pakistan ke mutaabik ye Android aur iPhone dono par, stable version mein, dheere dheere rollout ho raha hai, aur naye saal ke kuch din baad hat jayega. Aur \"New Year gift\" wale anjaan links mat kholo.\n\n#Shorts #WhatsApp #NewYear2027 #WhatsAppTricks #TechNews"),
 "05_AITools_Day16_Goblin_Tools": ("Day 16: Goblin Tools - bada kaam chhote steps mein, free #Shorts",
  "Aap 2027 ka kaunsa kaam chhote steps mein todoge? Comment karo!\n\n30 Din 30 AI Tools - Day 16: Goblin Tools (goblin.tools). Website free hai (sponsors ki madad se). 1) goblin.tools kholo aur Magic ToDo chuno. 2) Apna bada kaam likho - jaise exam ki taiyaari ya kamra saaf karna. 3) Button dabao: AI use chhote steps mein tod deta hai, har step par tick karo. Mirchi (spiciness) se detail kam ya zyada karo. Bonus: Estimator (kitna time lagega) aur Formalizer (message ko polite banao). Apni niji baatein mat likho.\n\n#Shorts #FreeAITools #AITools #Productivity #30Din30AITools"),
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
