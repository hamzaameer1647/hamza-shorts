import json, content, make
D = content.DATE
M = {
 "01_AI_Study_Plan_7_Din": ("AI se 7 din ka study plan: exam trick for students #Shorts",
  "Aap ka agla paper kab hai? Comment mein likho!\n\nAI se study plan 1 minute mein: free AI chatbot (ChatGPT ya Gemini) ko apna syllabus do - chapter ki list likh kar ya photo daal kar. Prompt likho: \"mera paper 7 din baad hai, roz 2 ghante padh sakta hoon, mushkil chapter pehle rakho\". Har din ke aakhir mein AI se aaj ke chapter ke 5 sawal poochho, jawab khud do aur check karwao. Aakhri din sirf revision. Dhyaan rahe: AI kabhi galti karta hai - zaroori baatein apni kitaab se milao aur notes khud likho.\n\n#Shorts #AIseKaam #StudyPlan #ExamTips #ChatGPT"),
 "02_Kamai_Video_Editing": ("Ghar baithe kamai: video editing ka kaam kaise shuru karein? #Shorts",
  "Aap ko editing aati hai ya seekhni hai? Comment karo!\n\nGhar baithe kamai ka idea: Reels aur Shorts ki video editing. 5 sawal: kya chahiye (phone ya laptop + koi free video editing app), kya seekhein (cut, captions, music, vertical 9:16 size - YouTube par free), pehla grahak kahan (paas ki dukaan, coaching center, free sample), online kaam kaise (5 videos ka portfolio + freelancing sites par profile), aur kitni kamai (koi guarantee nahi - kaam, speed aur mehnat par). Dhokhe wale paid courses se bacho.\n\n#Shorts #GharBaitheKamai #OnlineKamai #VideoEditing #Freelancing"),
 "03_Travel_Day12_Saudi_Arabia": ("Day 12: Saudi Arabia - Hegra, Elephant Rock, Jeddah #Shorts",
  "Day 13 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 12: Saudi Arabia. AlUla ka Hegra (lagbhag 2000 saal purane chattan kaat kar bane darwaaze, Saudi Arabia ki pehli UNESCO World Heritage site), AlUla ki Elephant Rock (haathi jaisi chattan), Riyadh ke paas Edge of the World, Jeddah ka Al-Balad (purane ghar, lakdi ki khidkiyan, UNESCO list mein) aur Riyadh ka Masmak qila (mitti ki eenton ka, ab museum).\n\n#Shorts #SaudiArabia #RozEkMulk #Travel #AlUla"),
 "04_Trending_India_Year_in_Search_2026": ("Google Year in Search 2026: India ne kya search kiya? #Shorts",
  "Aap ne is saal sabse zyada kya search kiya? Comment karo!\n\nGoogle ka India Year in Search 2026 (9 December 2026): overall top trending searches mein No. 1 Gold rate today, No. 2 IPL, phir Women's Premier League, FIFA World Cup, NPCI, No. 6 Silver rate today, T20 World Cup, aur No. 9 Google Gemini, No. 10 Claude - yaani top 10 mein 2 AI tools. ChatGPT overall top 10 mein nahi hai. Ye list sirf India ki hai; Pakistan ki Google list alag hoti hai. (Source: Google India blog, Beebom, Deccan Herald.)\n\n#Shorts #YearInSearch2026 #GoogleTrends #AI #Gemini"),
 "05_AITools_Day8_Google_Flow": ("Day 8: Google Flow - free AI video generator, roz 50 credits #Shorts",
  "Aap pehla kaunsa scene banaoge? Comment karo!\n\n30 Din 30 AI Tools - Day 8: Google Flow (labs.google/flow). Google account se sign in karo, scene likh kar batao (jaise \"baarish mein chai ki tapri, slow motion\") aur Create dabao. Free: roz 50 credits (rollover nahi); ek chhoti Veo 3.1 Lite clip (720p) mein lagbhag 10 credits. Sirf 18+ aur jin deshon mein Flow available hai - apne desh mein khol kar check karo. Har video mein Google ka chhupa SynthID watermark hota hai. Rush hours mein free users ko wait karna pad sakta hai.\n\n#Shorts #FreeAITools #GoogleFlow #FreeAIVideoGenerator #30Din30AITools"),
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
