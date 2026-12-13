import json, content, make
D = content.DATE
M = {
 "01_Career_AI_English_Interview_Practice": ("AI se English interview practice, bilkul free #Shorts",
  "Aap ka interview kab hai? Comment mein likho!\n\nAI se English interview practice: ChatGPT ya Gemini app kholo aur voice mode chaalu karo. Bolo: \"mera English interview lo, ek ek sawal poochho, aur galti par aasaan tareeqe se sudhaaro\". Example: \"I am having 2 years experience\" ki jagah \"I have 2 years of experience\". Har jawab ke baad poochho \"ise behtar kaise boloon?\" aur wo lines zor se dohraao. Jawab rato mat, sirf sach bolo - roz 10 minute practice se darr kam hota hai.\n\n#Shorts #AIseJob #InterviewTips #EnglishSpeaking #ChatGPT"),
 "02_Business_Gift_Hamper": ("Gift hamper business ghar se kaise shuru karein? #Shorts",
  "Aap pehla hamper kis ke liye banaoge? Comment karo!\n\nChhota business idea: ghar se gift hamper (shaadi aur New Year season). 4 step: 1) ek theme chuno - shaadi, birthday ya office New Year; 2) tokri, wrapping paper aur ribbon wholesale market se lo, khaane ki cheezein sirf sealed aur lambi expiry wali; 3) ek sundar sample hamper banao, achhi roshni mein photo lo aur WhatsApp status / Instagram par daalo; 4) paas ke office aur dukaanon se baat karo - New Year par wo ek saath kai hampers lete hain. Sach baat: kamai ki koi guarantee nahi - har hamper ka daam saamaan aur mehnat jod kar pehle tay karo.\n\n#Shorts #ChhotaBusiness #GharBaitheKamai #GiftHamper #BusinessIdeas"),
 "03_Travel_Day13_Sri_Lanka": ("Day 13: Sri Lanka - Sigiriya, Nine Arch Bridge, Galle #Shorts",
  "Day 14 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 13: Sri Lanka. Sigiriya (lagbhag 200 m oonchi chattan, upar 5vi sadi ka mahal/qila, UNESCO), Ella ka Nine Arch Bridge (jungle ke beech 9 mehraab, upar se train), Galle Fort (samandar kinaare 400+ saal purana qila aur safed lighthouse, UNESCO), Nuwara Eliya (chai ke baagh, saal bhar thanda mausam) aur Yala National Park (jeep safari mein haathi, kismat ho to tendua).\n\n#Shorts #SriLanka #RozEkMulk #Travel #Sigiriya"),
 "04_Trending_Board_Exam_2027_AI_Revision": ("Board Exam 2027: 65 din bache, AI se revision ke 3 tarike #Shorts",
  "Aap ka pehla paper kaunsa hai? Comment karo!\n\nCBSE Board Exam 2027 date sheet ke mutaabik Class 10 aur 12 ke theory paper 16 February 2027 se shuru (subah 10:30 baje); Class 10 ke 9 March tak, Class 12 ke 9 April tak. AI se revision ke 3 tarike: 1) AI se chapter ka 10 sawal / 20 minute ka mock test banwao aur ghadi laga kar likho; 2) jawab check karwao aur galtiyon ki list banwao, agle din wahi dobara padho; 3) jo topic samajh na aaye, AI se aasaan bhasha mein udaaharan ke saath samjho. AI se sirf practice karo - jawab NCERT ki kitaab se milao. Pakistan ke students: apne board ki date sheet alag se check karo. Official date sheet: cbse.gov.in (source: News On AIR, Republic World).\n\n#Shorts #BoardExam2027 #CBSE #StudyTips #AIseKaam"),
 "05_AITools_Day9_Photomath": ("Day 9: Photomath - math ka sawal photo se hal, free #Shorts",
  "Ganit ka kaunsa chapter sabse mushkil lagta hai? Comment karo!\n\n30 Din 30 AI Tools - Day 9: Photomath (ab Google ka app, Android + iPhone). Camera sawal par rakho - kitaab ka ho ya copy par likha - aur step-by-step hal dekho. Google Photomath help ke mutaabik step-by-step hal (arithmetic se calculus tak) free hain; Photomath Plus (paid) mein animated tutorials aur extra hints milte hain. Pehle sawal khud hal karo, phir Photomath se check karo - nakal ki aadat mat daalo.\n\n#Shorts #FreeAITools #Photomath #MathsTricks #30Din30AITools"),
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
