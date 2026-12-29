import json, content, make
D = content.DATE
M = {
 "01_AI_Answer_Check_Examiner": ("AI se answer check karo: board exam trick #Shorts",
  "Aap kis subject ka jawab check karwaoge? Comment mein likho!\n\nBoard exam trick: AI ko examiner bana kar apna likha jawab check karo. 1) Apne haath se likhe jawab ki photo ChatGPT ya Gemini mein daalo. 2) Likho: \"Tum board examiner ho. Ye sawal 5 marks ka hai, mera jawab jaancho aur marks do.\" 3) Poochho: kaunse points chhoot gaye, galti kahan hai? 4) Jawab khud dobara likho aur phir se check karwao - AI se nakal mat karo. AI se galti ho sakti hai, isliye jawab ko kitaab aur teacher se zaroor milao. India aur Pakistan dono ke students ke liye.\n\n#Shorts #BoardExam #AIForStudents #StudyTips #ExamTips"),
 "02_Kamai_Translation_Ka_Kaam": ("Ghar baithe kamai: translation ka kaam, 5 step #Shorts",
  "Aap kaunsi 2 bhashayein jaante ho? Comment karo!\n\nGhar baithe kamai ka idea: Hindi, Urdu aur English aati hai to translation ka kaam. 5 step: 1) Apni bhasha ki jodi chuno (jaise English se Hindi ya English se Urdu). 2) AI se pehla draft banwao, par har line khud padho - machine se matlab badal sakta hai. 3) 3 chhote samples banao (letter, menu, product ki jaankari). 4) Grahak: paas ke school, coaching, dukaanein aur freelancing websites. 5) Rate pehle tay karo, jaise har page ka. Kamai ki koi guarantee nahi. Jo kaam dene se pehle fees maange, wahan se door raho.\n\n#Shorts #GharBaitheKamai #OnlineEarning #Translation #Freelancing"),
 "03_Travel_Day18_Uzbekistan": ("Day 18: Uzbekistan - Samarkand, Bukhara, Khiva #Shorts",
  "Day 19 ke liye kaunsa desh? Comment mein batao!\n\nRoz Ek Mulk - Day 18: Uzbekistan (purana Silk Road). Samarkand ka Registan (bada chowk, teen taraf teen purane madrasas), Shah-i-Zinda (neeli tiles wali purani imaaraton ki lambi gali), Bukhara ki Kalyan meenar (lagbhag 900 saal purani, 45 meter se oonchi), Khiva ka Itchan Kala (deewaron ke andar poora purana shehar, UNESCO World Heritage), Tashkent metro (har station alag, jaise museum) aur Charvak jheel (Tashkent ke paas pahadon ke beech). Mazedaar baat: Uzbekistan se samundar tak jaane ke liye do desh paar karne padte hain - aise duniya mein sirf 2 desh hain (doosra Liechtenstein).\n\n#Shorts #Uzbekistan #RozEkMulk #Travel #Samarkand"),
 "04_Trending_New_Year_2027_AI_Card": ("Happy New Year 2027: AI se greeting card banao, free #Shorts",
  "Aap pehla card kis ke liye banaoge? Comment karo!\n\nNew Year 2027 ka greeting card AI se: 1) Gemini ya ChatGPT app kholo - dono free mein bhi tasveer banaate hain, par roz ki limit hai. 2) Prompt: \"Happy New Year 2027 ka card banao, rangeen aatishbaazi, beech mein sundar akshar.\" 3) Kaho: neeche hamaare parivaar ka naam likho. 4) Spelling dhyaan se check karo - AI kabhi kabhi akshar galat likh deta hai, to bolo theek karo. Saath mein 2 line ki chhoti wish bhi apni bhasha mein likhwao. Dhyaan rahe: \"New Year gift\" wale anjaan links mat kholna, ye aksar dhokha hote hain.\n\n#Shorts #HappyNewYear2027 #NewYear2027 #AITricks #FreeAI"),
 "05_AITools_Day14_ChatPDF": ("Day 14: ChatPDF - PDF se baat karo, free #Shorts",
  "Aap kis PDF se baat karoge? Comment karo!\n\n30 Din 30 AI Tools - Day 14: ChatPDF. chatpdf.com par apni PDF daalo aur usse kuch bhi poochho. ChatPDF ki website ke mutaabik: free plan mein roz 2 documents, shuru karne ke liye account zaroori nahi, PDF kisi bhi bhasha mein aur sawal apni bhasha mein, aur har jawab ke saath source (PDF ki wahi jagah). Exam trick: \"is chapter se 10 sawal banao\", phir khud jawab do. Zaroori baat kitaab mein khud padho, aur apne niji documents upload mat karo.\n\n#Shorts #FreeAITools #ChatPDF #StudyTips #30Din30AITools"),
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
