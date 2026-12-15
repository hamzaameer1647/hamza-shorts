import json, content, make
D = content.DATE
M = {
 "01_Career_AI_Career_Options": ("AI se career kaise chunein? 10th/12th ke baad #Shorts",
  "Aap ko kaunsa subject sabse zyada pasand hai? Comment mein likho!\n\nAI se career guidance, 3 step: 1) ChatGPT ya Gemini (free) ko apne baare mein batao - kaunse subject pasand hain aur kis mein marks achhe hain. 2) Likho: \"mere liye 5 career options batao, har ek ka course aur kitne saal\". Example: computer pasand + maths theek = BCA, web design ya data analyst jaise raaste. 3) Jo option pasand aaye, bolo: \"mujhe 3 mahine ka plan do, har hafte kya seekhoon\". Dhyaan rahe: AI sirf salah deta hai - college, fees aur admission ki baat official website aur apne teacher se pakki karo. India (10th/12th) aur Pakistan (Matric/Inter) dono ke students ke liye.\n\n#Shorts #CareerGuidance #AIseKaam #After12th #StudentLife"),
 "02_Business_Ghar_Se_Silai_Alteration": ("Ghar se silai ka kaam kaise shuru karein? #Shorts",
  "Aap ko silai aati hai, ya seekhni hai? Comment karo!\n\nChhota business idea: ghar se silai aur alteration (shaadi season mein maang). 5 sawal: kya chahiye (silai machine, kainchi, inch tape, dhaaga, ghar ka ek kona); kaunsa kaam pehle (alteration - fitting, lambaai kam karna, button aur zip badalna); grahak kahan se (padosi, WhatsApp status, paas ki kapde ki dukaanein); rate kaise rakhein (paas ke tailors ke rate dekho, har kaam ka rate pehle bata do); kamai kitni (koi guarantee nahi - samay par delivery aur saaf silai se grahak dobara aate hain).\n\n#Shorts #GharBaitheKamai #SmallBusiness #Silai #BusinessIdeas"),
 "03_Travel_Day15_Bhutan": ("Day 15: Bhutan - Tiger's Nest, Punakha, Dochula #Shorts",
  "Day 16 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 15: Bhutan. Paro ka Tiger's Nest (Paro Taktsang, kareeb 3000 meter oonchai par chattan se chipki monastery), Punakha Dzong (do nadiyon ke sangam par, lagbhag 400 saal purana, basant mein baingani jacaranda phool), Dochula Pass (108 chhote stupas/chortens, saaf mausam mein Himalaya), Thimphu ka Tashichho Dzong (safed deewarein, laal chhatein, sarkaar ke daftar) aur Buddha Dordenma (pahaadi par lagbhag 51 meter oonchi sunehri moorti).\n\n#Shorts #Bhutan #RozEkMulk #Travel #TigersNest"),
 "04_Trending_ChatGPT_GPT_Live_Voice": ("ChatGPT voice badal gayi: ab sirf GPT-Live #Shorts",
  "Aap ChatGPT se bol kar kya poochhte ho? Comment karo!\n\n11 December 2026 se ChatGPT ke Advanced Voice aur Standard Voice band ho gaye - har voice chat ab GPT-Live par chalti hai (users apne aap shift ho gaye). GPT-Live bolte hue bhi sunta hai: aap beech mein tok sakte ho aur sochte waqt ye chup reh kar intezaar karta hai. Free users ko bhi milta hai par halka (mini) model; Go, Plus aur Pro ko poora GPT-Live. Camera/video aur screen share wali voice chat abhi Advanced Voice par hi chalti hai. Purani chats history mein rehti hain, Read Aloud button waisa hi hai. Ye badlav duniya bhar ke ChatGPT users ke liye hai - India aur Pakistan dono. Sources: Gizbot, TechRadar, Interesting Engineering, Open Magazine.\n\n#Shorts #ChatGPT #GPTLive #AINews #OpenAI"),
 "05_AITools_Day11_TurboScribe": ("Day 11: TurboScribe - recording se text, free #Shorts",
  "Aap kis recording ko text mein badloge? Comment karo!\n\n30 Din 30 AI Tools - Day 11: TurboScribe (AI transcription). turboscribe.ai kholo, Google account ya email se sign up karo (credit card nahi chahiye), recording ki file daalo (MP3, MP4, M4A, WAV...) aur bhasha chuno - 98+ bhashayein, Hindi aur Urdu bhi. Kuch minute mein poora text, phir PDF, Word (DOCX), TXT ya subtitles (SRT) mein download. Free plan (TurboScribe pricing page ke mutaabik): roz 3 files, har file 30 minute tak; bade/zyada files ke liye paid Unlimited plan. AI se galti ho sakti hai - naam aur number khud milao, aur kisi ki awaaz uski ijaazat se hi record karo.\n\n#Shorts #FreeAITools #TurboScribe #AIForStudents #30Din30AITools"),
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
