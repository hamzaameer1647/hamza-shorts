import json, content, make
M = {
 "01_Career_Tell_Me_About_Yourself": ("Tell me about yourself? AI se 30 second ka jawab #Shorts",
  "Aap ke jawab ki pehli line kya hogi? Comment mein likho!\n\nInterview ka pehla sawal \"Tell me about yourself\" - AI se 30 second ka jawab aise banao: AI ko apni CV + job ad do, jawab ke 3 hisse rakho (abhi kya karte ho, kya seekha, ye job kyun), sirf sach likho aur 3 baar bol kar practice karo. India aur Pakistan dono ke job interviews ke liye.\n\n#Shorts #InterviewTips #AIseKaam #TellMeAboutYourself #Naukri"),
 "02_Business_Plant_Nursery": ("Ghar ki chhat se plant business: 4 galat baatein #Shorts",
  "Aap pehla kaunsa paudha rakhoge? Comment karo!\n\nChhota business idea: ghar ki chhat ya balcony se paudhon ki nursery. 4 galat baatein aur sach: badi zameen zaroori nahi, cutting se naye paudhe, aasaan paudhe pehle, WhatsApp/Instagram se pados mein bechna. Kamai ki koi guarantee nahi - mehnat aur dekhbhaal par depend karta hai.\n\n#Shorts #BusinessIdea #GharBaitheKamai #PlantNursery #SmallBusiness"),
 "03_Travel_Day9_Japan": ("Day 9: Japan - Mount Fuji, Fushimi Inari, Kinkaku-ji #Shorts",
  "Day 10 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 9: Japan ki top 5 jagahen: Arashiyama bamboo raasta (Kyoto), Himeji Castle (400+ saal purana safed qila), Kinkaku-ji Golden Pavilion, Fushimi Inari ke hazaaron torii, aur Mount Fuji (3776 m) Chureito Pagoda se.\n\n#Shorts #Japan #RozEkMulk #Travel #MountFuji"),
 "04_Trending_Gemini_Tasks_Free": ("Gemini Tasks ab FREE: AI jo aap ka kaam khud kare #Shorts",
  "Aap Gemini ko pehla kaam kya doge? Comment karo!\n\nGoogle ka Tasks in Gemini ab free hai: India mein 17 Nov 2026 se, aur 2 Dec 2026 se 190 deshon mein (EU, UK, Switzerland aur Nigeria ko chhod kar, Google ke mutabiq). Gemini app mein Chat ko Task par badlo - jaise subah ki briefing, flight/hotel ke daam par nazar, research report. Free mein ek saath 15 tasks tak, 18+ personal Google account. Pakistan: apni Gemini app mein Task option check karo. Call aur payment wale features abhi sirf US mein hain.\n\n#Shorts #Gemini #GoogleGemini #FreeAI #AITools"),
 "05_AITools_Day5_Gamma": ("Day 5: Gamma AI - 1 line se poori PPT, free tool #Shorts",
  "Aap ki agli presentation kis topic par hai? Comment karo!\n\n30 Din 30 AI Tools - Day 5: Gamma. Ek prompt se presentation: free plan mein 400 AI credits sign-up par (ek hi baar, har mahine nahi), ek baar mein 10 slides (cards) tak, PPT/PDF export free mein bhi. Free slides par \"Made with Gamma\" badge rehta hai. Facts hamesha khud check karo.\n\n#Shorts #FreeAITools #Gamma #AIPresentation #30Din30AITools"),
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
    f.write("# Photo credits 2026-12-07 (Wikimedia Commons)\n\n")
    for k, (a, l, u) in content.META.items(): f.write(f"- hs_2026-12-07_{k}.jpg: {a} / {l} - {u}\n")
print({k: len(v["title"]) for k, v in out.items()})
