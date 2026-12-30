import json, content, make
D = content.DATE
M = {
 "01_Career_Interview_Weakness_Jawab": ("Interview: \"Aapki weakness kya hai?\" AI se sahi jawab #Shorts",
  "Aap ki ek weakness kya hai? Comment mein likho!\n\nInterview ka mushkil sawal \"Aapki weakness kya hai?\" - AI se sahi jawab, 3 step: 1) ChatGPT ya Gemini ko apni ek sachchi, chhoti kamzori batao (jaise sab ke saamne bolne mein ghabrahat). 2) Likho: \"iska 30 second ka jawab banao - kamzori, aur main use kaise sudhaar raha hoon.\" 3) AI se kaho \"interviewer bano aur ye sawal poochho\", aur bol kar 3 baar practice karo. Galat jawab: \"meri koi weakness nahi\" ya \"main perfectionist hoon\". Jhooth mat bolo, ratta mat maaro - jawab apne shabdon mein. India aur Pakistan dono ke job seekers ke liye.\n\n#Shorts #InterviewTips #AIForJobs #Career #JobInterview"),
 "02_Business_Ghar_Se_Press_Ka_Kaam": ("Ghar se press (istri) ka kaam kaise shuru karein? #Shorts",
  "Aap ke ghar mein press kaun karta hai? Comment karo!\n\nChhota business idea, kam paise mein: ghar se kapde press (istri) karne ka kaam. 5 sawal: 1) Kya chahiye? Achhi press, mez ya board, saaf kapda. 2) Kahan se shuru? Ghar ke ek kone se - bijli ka kharcha aur bachchon ki suraksha (garam press) dhyaan mein rakho. 3) Grahak kaun? Padosi, office jaane wale, hostel ke students - WhatsApp par batao. 4) Rate: har kapde ka rate pehle tay karo, list banao, ginti likh kar lo aur gin kar lautaao. 5) Aage: dhulai bhi jod sakte ho; kapde samay par lautaao. Kamai ki koi guarantee nahi.\n\n#Shorts #SmallBusiness #GharBaitheKamai #BusinessIdeas #LowInvestment"),
 "03_Travel_Day19_Vietnam": ("Day 19: Vietnam - Ha Long Bay, Hoi An, Son Doong #Shorts",
  "Day 20 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 19: Vietnam. Ha Long Bay (samundar mein lagbhag 1600 chhote bade taapu, UNESCO World Heritage), Hanoi ki Hoan Kiem jheel aur Turtle Tower, Hoi An (peeli purani galiyan aur rang birangi laaltainein, UNESCO), Son Doong (duniya ki sabse badi gufa, andar jungle), Sapa (seedhi jaise dhaan ke khet; paas mein Fansipan, Indochina ki sabse oonchi choti) aur Mekong delta ka tairta bazaar (naavon par phal aur sabziyan).\n\n#Shorts #Vietnam #RozEkMulk #Travel #HaLongBay"),
 "04_Trending_ChatGPT_Sound_Effects": ("ChatGPT ab sound effects banata hai: OpenAI Sound #Shorts",
  "Aap AI se kaunsi awaaz banaoge? Comment karo!\n\nOpenAI ne 23 December 2026 ko ChatGPT (aur Codex) mein sound generation shuru kiya: likh kar batao aur ChatGPT sound effects, mahaul ki awaaz (baarish, bijli), instrumental music aur speech stereo mein banata hai, follow-up se badal bhi sakte ho. Neowin, Android Headlines aur ARY News ke mutaabik: sirf paid plans par (ChatGPT Go se upar), free plan par nahi; abhi web aur desktop par, phone app par listed nahi. Gaane/lyrics, kisi artist ki style aur voice cloning nahi; har clip mein SynthID watermark. Apne desh mein plan aur price app mein khud check karo.\n\n#Shorts #ChatGPT #OpenAI #AINews #SoundEffects"),
 "05_AITools_Day15_ChatGPT_Study_Mode": ("Day 15: ChatGPT Study Mode - AI se samajh kar padho #Shorts",
  "Aap Study Mode se kaunsa chapter samjhoge? Comment karo!\n\n30 Din 30 AI Tools - Day 15: ChatGPT ka Study Mode. 1) ChatGPT kholo, Tools mein \"Study and learn\" chuno (OpenAI ke mutaabik free account par bhi; menu na dikhe to app update karo). 2) Apna sawal poochho - jaise \"photosynthesis samjhao\" ya maths ka sawal. Seedha jawab ki jagah AI hint deta hai, sawal poochhta hai aur step by step aap se hal karwaata hai. 3) Aakhir mein kaho \"is chapter par mera quiz lo\". AI se bhi galti ho sakti hai, zaroori baat kitaab aur teacher se milao.\n\n#Shorts #FreeAITools #ChatGPT #StudyTips #30Din30AITools"),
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
