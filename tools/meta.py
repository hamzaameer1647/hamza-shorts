import json, content, make
D = content.DATE
M = {
 "01_Career_AI_Stream_Test_10th": ("10th ke baad Science, Commerce ya Arts? AI se test #Shorts",
  "Aap ko kaunsi stream pasand hai? Comment mein likho!\n\n10th ke baad stream kaise chunein - AI se 10 sawal ka test, 3 step: 1) ChatGPT ya Gemini (free) mein likho: \"mujh se 10 sawal poochho, ek ek karke\". 2) Sachche jawab do - kaunsa subject achha lagta hai, kya karna pasand hai. 3) Poochho: \"mere liye kaunsi stream theek hai aur kyun? Har stream ke 3 career bhi batao\". Example: lab aur maths pasand = Science (doctor, engineer); hisaab aur business = Commerce (CA, banking); likhna ya design = Arts (designer, teacher). AI sirf salah deta hai - faisla ghar walon aur teacher se baat karke lo. India aur Pakistan dono ke students ke liye.\n\n#Shorts #CareerGuidance #AIForStudents #10thKeBaad #StreamSelection"),
 "02_Business_Sardiyon_Ka_Halwa_Laddoo": ("Sardiyon ka business: ghar se halwa aur laddoo #Shorts",
  "Aap sardiyon mein sabse achha kya banaate ho? Comment karo!\n\nChhota business idea: sardiyon mein ghar se gajar ka halwa, til/gud ke laddoo aur pinni ke order. 5 sawal: kya banayein (jo sabse achha banta hai wahi pehle), kya chahiye (ghar ki rasoi, badi kadhai, saaf dabbe, poori safai), grahak kahan se (padosi, WhatsApp status, office/society group - pehle thoda chakhne ko do), rate kaise (saamaan + gas ka kharcha jod kar, dabbe par banaane ki tareekh), aur kamai - koi guarantee nahi. Khaane ka kaam hai to apne ilaake ki food authority ke registration ki jaankari lo (India: FSSAI; Pakistan: apne soobe ki food authority).\n\n#Shorts #SmallBusiness #GharBaitheKamai #BusinessIdeas #GajarKaHalwa"),
 "03_Travel_Day17_Maldives": ("Day 17: Maldives - Male, Hulhumale, water villa #Shorts",
  "Day 18 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 17: Maldives (1000 se zyada chhote coral taapu). Rajdhani Male (ek chhote taapu par poora shehar), Sinamale Bridge (samundar ke upar pul, Male ko airport wale taapu se jodta hai), Hulhumale (samundar se ret nikaal kar banaya gaya taapu, sundar beach), water villas (paani par bane ghar), manta ray (snorkeling mein paas se) aur atoll (moonge ke gol taapu). Maldives ko duniya ka sabse neecha desh maana jaata hai.\n\n#Shorts #Maldives #RozEkMulk #Travel #MaldivesTravel"),
 "04_Trending_Claude_Voice_Urdu_Tamil_Telugu": ("Claude AI ab Urdu, Tamil, Telugu mein bolta hai #Shorts",
  "Aap AI se kis bhasha mein baat karoge? Comment karo!\n\nAnthropic ne 18 December 2026 ko India mein elaan kiya: Claude ke voice mode mein 5 nayi bhashayein - Tamil, Telugu, Marathi, Kannada aur Urdu (voice mode ab 50 bhashaon mein, pehle 15). Dictation (bol kar likhwaana) ab 60 bhashaon mein (pehle 23), Bengali, Gujarati, Punjabi, Malayalam aur Assamese bhi. Nayi bhashayein abhi beta mein hain aur free samet sabhi plans par. Live translation (ek phone par do log, alag bhasha) beta mein, paid plans (Pro/Max/Ultra) ke liye. Elaan India mein hua - Pakistan mein Urdu ke liye app update karke dekho. Sources: YourStory (PTI), Business Standard, Social Samosa.\n\n#Shorts #ClaudeAI #AINews #Urdu #IndianLanguages"),
 "05_AITools_Day13_Mapify": ("Day 13: Mapify - PDF aur video se mind map, free #Shorts",
  "Aap kis chapter ka mind map banaoge? Comment karo!\n\n30 Din 30 AI Tools - Day 13: Mapify (AI mind map). mapify.so par free account banao, apni PDF daalo ya YouTube video ka link - AI thodi der mein poora mind map bana deta hai, har mukhya baat ek shaakha mein. Free plan (Mapify pricing page ke mutaabik): 30 AI credits ek baar, 5 PDF/Doc aur 5 YouTube videos ke mind map. Mind map se dohraana aasaan hai, par poora chapter khud bhi padho - AI se galti ho sakti hai.\n\n#Shorts #FreeAITools #Mapify #StudyTips #30Din30AITools"),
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
