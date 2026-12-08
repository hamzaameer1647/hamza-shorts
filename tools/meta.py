import json, content, make
D = content.DATE
M = {
 "01_AI_Handwritten_List_To_Excel": ("AI se Excel table: haath ki list ki photo do #Shorts",
  "Aap kaunsi list table banaoge - dukaan ka hisaab, ghar ka kharcha ya office ka stock? Comment karo!\n\nAI se Excel ka kaam: haath se likhi list ki saaf photo lo, ChatGPT ya Gemini mein daalo aur likho \"is list ko table banao: item, quantity, rate, total\". Table copy karke Excel ya Google Sheets mein paste karo. Dhyaan rahe: AI kabhi number galat padh sakta hai, har total khud check karo.\n\n#Shorts #AIseKaam #Excel #ChatGPT #Gemini"),
 "02_Kamai_Mehndi_Artist": ("Ghar baithe kamai: Mehndi ka kaam kaise shuru karein? #Shorts",
  "Aap ka favourite mehndi design kaunsa hai? Comment karo!\n\nShaadi ka season hai - ghar se mehndi lagaane ka kaam: kya chahiye (cone, achhi mehndi, practice), kaise seekhein, grahak kahan se (Instagram, WhatsApp status), rate kaise rakhein (simple aur dulhan mehndi alag). Sirf natural mehndi, kaali chemical mehndi nahi, pehle patch test. Kamai ki koi guarantee nahi - mehnat aur design par depend karta hai.\n\n#Shorts #GharBaitheKamai #Mehndi #BusinessIdea #SmallBusiness"),
 "03_Travel_Day10_Switzerland": ("Day 10: Switzerland - Matterhorn, Jungfraujoch, Lucerne #Shorts",
  "Day 11 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 10: Switzerland. Zermatt ka Matterhorn (4478 m), Jungfraujoch - Top of Europe (3454 m, Europe ka sabse ooncha railway station), Lucerne ka Chapel Bridge (Kapellbrucke), Lauterbrunnen - 72 jharnon wali ghaati aur Staubbach jharna, aur Lake Geneva ke kinaare Chillon Castle.\n\n#Shorts #Switzerland #RozEkMulk #Travel #Matterhorn"),
 "04_Trending_Instagram_AI_Label": ("Instagram ka naya AI rule: bina label reach band? #Shorts",
  "Aap AI photo par label lagaate ho ya nahi? Comment karo!\n\nInstagram ka naya rule (2 December 2026 se, news reports ke mutaabik): asli jaisi dikhne wali AI photo ya video par AI label nahi hai, to wo Explore/Reels suggestions mein naye logon ko recommend nahi hogi. Post hategi nahi. Cartoon, animation aur chhote AI edits par label zaroori nahi. Baar baar bina label post karne par poori profile ki recommendation ruk sakti hai. Instagram ke mutaabik label se reach kam nahi hoti. Meta ne ye nahi bataya ke ye har desh mein ek saath hai ya nahi - India/Pakistan mein apni app mein check karo.\n\n#Shorts #Instagram #AILabel #InstagramUpdate #AI"),
 "05_AITools_Day6_QuillBot": ("Day 6: QuillBot - free AI jo English line saaf kare #Shorts",
  "Aap ko kaunsi English line sudhaarni hai? Comment karo!\n\n30 Din 30 AI Tools - Day 6: QuillBot Paraphraser. quillbot.com par apni English line daalo, Paraphrase dabao, aur saaf, polite line pao. Free plan: ek baar mein 125 shabd tak, Standard aur Fluency modes. CV, email aur assignment ke liye kaam ka - par matlab badla to nahi, khud padh kar check karo.\n\n#Shorts #FreeAITools #QuillBot #EnglishSeekho #30Din30AITools"),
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
