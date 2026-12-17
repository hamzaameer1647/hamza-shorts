import json, content, make
D = content.DATE
M = {
 "01_AI_Flashcards_Yaad_Pakka": ("AI se flashcards banao: padha hua yaad rahega #Shorts",
  "Aap ka sabse mushkil chapter kaunsa hai? Comment mein likho!\n\nAI se padhai ki trick - flashcards. 1) Apne notes ki photo ya PDF ChatGPT ya Gemini (free) ko do. 2) Likho: \"is chapter se 10 flashcards banao, aage sawal, peeche chhota jawab\". 3) Bolo: \"mujh se ek ek karke poochho, aur jo galat ho wo ant mein dobara poochho\". Baar baar padhne se behtar hai khud ko test karna. Dhyaan rahe: AI se galti ho sakti hai - jawab kitaab se milao, aur roz sirf 10 minute dohraao. India aur Pakistan dono ke students ke liye (board exam, college, competitive exam).\n\n#Shorts #AIForStudents #StudyTips #BoardExam #AIseKaam"),
 "02_Kamai_Ghar_Se_CV_Banane_Ka_Kaam": ("Ghar baithe CV banane ka kaam: 4 galat baatein #Shorts",
  "Aap ne kabhi apni CV khud banayi hai? Comment karo!\n\nGhar baithe kamai idea: dusron ki CV / resume banana. 4 galat baatein: 1) \"badi degree chahiye\" - saaf format, sahi spelling aur Word ya Google Docs aana kaafi hai; 2) \"AI se copy-paste kaafi\" - AI bas pehla draft deta hai, har detail grahak se check karo; 3) \"grahak sirf online milenge\" - paas ki photocopy dukaan, coaching aur WhatsApp status se bhi milte hain; 4) \"jhootha experience daal do\" - bilkul nahi, sirf sach likho. Har CV ka rate pehle tay karo. Kamai ki koi guarantee nahi - achha kaam hi naye grahak laata hai.\n\n#Shorts #GharBaitheKamai #OnlineKamai #CV #SideIncome"),
 "03_Travel_Day16_Bangladesh": ("Day 16: Bangladesh - Cox's Bazar, Sundarbans, Ratargul #Shorts",
  "Day 17 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 16: Bangladesh. Cox's Bazar (lagbhag 120 km lamba retila samundar kinaara, duniya ke sabse lambe natural beaches mein se ek), Sundarbans (duniya ka sabse bada mangrove jungle, Royal Bengal tiger ka ghar, UNESCO), Dhaka ka Ahsan Manzil (Buriganga / Boodhiganga nadi kinaare gulaabi mahal, ab museum), Sylhet ka Ratargul (paani mein dooba jungle, baarish ke mausam mein naav ki sair) aur Sreemangal (hare bhare chai ke baagh, \"chai ki rajdhani\").\n\n#Shorts #Bangladesh #RozEkMulk #Travel #CoxsBazar"),
 "04_Trending_Meta_Muse_AI_Agent_India": ("Meta Muse AI agent India mein: kaam khud karega #Shorts",
  "Aap AI agent se sabse pehle kaunsa kaam karwaoge? Comment karo!\n\nMeta ne 15 December 2026 ko apna AI agent \"Muse\" India mein launch kiya (18+). Ye sirf jawab nahi deta, kaam khud karta hai: schedule aur email sambhaalna, roz ki briefing, khana mangaana, ticket dhoondhna aur shopping - Zomato, Swiggy, MakeMyTrip jaise apps se judta hai. WhatsApp mein alag chat ki tarah aur iPhone app mein milta hai; Android baad mein (date abhi nahi). Basic istemaal free, zyada kaam ke liye paid plan. Email bhejne ya khareedne se pehle approval maangta hai. Abhi sirf India mein - Pakistan mein launch ki koi khabar nahi. Sources: TechCrunch, TechRepublic.\n\n#Shorts #MetaMuse #AIAgent #AINews #WhatsApp"),
 "05_AITools_Day12_Grammarly": ("Day 12: Grammarly - English ki galti free mein theek #Shorts",
  "Aap English mein sabse zyada kya likhte ho? Comment karo!\n\n30 Din 30 AI Tools - Day 12: Grammarly. grammarly.com par free account banao, Chrome extension lagao ya phone ka keyboard. Email, CV ya assignment likho - galat spelling aur grammar ke neeche laal line aati hai, ek click mein theek. Ye tone bhi batata hai (baat sakht lagti hai ya friendly). Free plan (Grammarly plans page ke mutaabik): har mahine 100 AI prompts; poora sentence rewrite aur tone badalna paid Pro mein. Har suggestion sahi nahi hota - bhejne se pehle khud padho.\n\n#Shorts #FreeAITools #Grammarly #EnglishTips #30Din30AITools"),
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
