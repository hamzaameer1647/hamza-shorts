# 2026-12-14 — 5 Shorts (voice sentence mode, simple Hindi voice, karaoke captions on all). See make.py docstring.
import json, os
DATE = "2026-12-14"
PHOTO_DIR = "photos"
def P(s): return f"hs_{DATE}_{s}.jpg"

# filename key -> (author, license, commons file page)  (written from the Commons API by the photo step)
META = {k: tuple(v) for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_meta.json"))).items()}
CREDITS = {P(k): f"Photo: {a} / {l} (Wikimedia Commons)" for k, (a, l, u) in META.items()}

END = "Comment karo + Follow karo: Hamza Ameer"

VIDEOS = [
 {"id": "01_AI_Purane_Paper_Important_Topics", "style": "beforeafter", "format": "before/after + steps", "mood": "upbeat", "speed": 1.28,
  "category": "AI SE PADHAI • BOARD EXAM", "accent": (60, 200, 120), "panel": (10, 26, 20), "captions": True, "cap_accent": (90, 230, 150),
  "scenes": [
   {"photo": P("01_d"), "title": "AI se *important topics* nikalo", "before": "Poori kitaab, kahan se shuru?", "after": "Baar baar aane wale topic pehle", "after_sent": 1,
    "tts": "बोर्ड का पेपर पास है, और किताब बहुत मोटी? ए आई से पुराने पेपर का राज़ निकालो, कौन से [topic] बार बार आते हैं!",
    "say": "Board ka paper paas hai, aur kitaab bahut moti? AI se purane paper ka raaz nikaalo, kaunse topic baar baar aate hain!"},
   {"photo": P("01_e"), "title": "Step 1: *5 saal ke paper*", "sub": "Photo ya PDF • ChatGPT ya Gemini ko do",
    "tts": "स्टेप एक: पिछले पाँच साल के पेपर लो, और उनकी फ़ोटो या [PDF], ए आई को दो।",
    "say": "Step ek: pichhle 5 saal ke paper lo, aur un ki photo ya PDF, AI ko do."},
   {"photo": P("01_c"), "title": "Step 2: *ye prompt* likho", "sub": "\"Kaunsa topic kitni baar aaya? List banao\"",
    "tts": "स्टेप दो: लिखो, इन पेपरों में कौन सा [topic] कितनी बार आया, सबसे ज़्यादा वाले ऊपर रख कर, लिस्ट बनाओ।",
    "say": "Step do: likho, in paperon mein kaunsa topic kitni baar aaya, sabse zyada wale upar rakh kar, list banao."},
   {"photo": P("01_a"), "title": "*Pehle vs Ab*", "before": "Shuru se aakhir tak, bina plan", "after": "Pehle wo topic jo 4-5 baar aaye", "after_sent": 1,
    "tts": "पहले, आप किताब शुरू से पढ़ते थे। अब, पहले वो [topics] पढ़ो, जो चार पाँच बार आ चुके हैं।",
    "say": "Pehle, aap kitaab shuru se padhte the. Ab, pehle wo topics padho, jo 4 5 baar aa chuke hain."},
   {"photo": P("01_b"), "title": "Step 3: *naye sawal* practice", "sub": "\"Inhi topics se 5 naye sawal banao\"",
    "tts": "स्टेप तीन: बोलो, इन्हीं [topics] से पाँच नए सवाल बनाओ। ख़ुद लिखो, फिर ए आई से [check] करवाओ।",
    "say": "Step teen: bolo, inhi topics se 5 naye sawal banao. Khud likho, phir AI se check karwao."},
   {"photo": P("01_f"), "title": "*Dhyaan* rahe", "sub": "Ye sirf andaaza hai • poora syllabus padho",
    "tts": "ध्यान रहे: ये सिर्फ़ अंदाज़ा है, पेपर में कुछ भी आ सकता है। पूरा [syllabus] पढ़ो, बस शुरुआत सही [topic] से करो।",
    "say": "Dhyaan rahe: ye sirf andaaza hai, paper mein kuch bhi aa sakta hai. Poora syllabus padho, bas shuruaat sahi topic se karo."},
   {"photo": P("01_d"), "kb": "out", "title": "Sabse *mushkil subject*?", "sub": END,
    "tts": "आपका सबसे मुश्किल [subject] कौन सा है? कमेंट करो, फ़ॉलो करो। क्योंकि अगर,",
    "say": "Aap ka sabse mushkil subject kaunsa hai? Comment karo, follow karo. Kyunki agar,"},
  ]},
 {"id": "02_Kamai_Typing_Data_Entry", "style": "polaroid", "format": "myth vs fact", "mood": "warm", "speed": 1.30,
  "category": "GHAR BAITHE KAMAI • TYPING", "accent": (230, 90, 60), "paper": (238, 232, 244), "captions": True, "cap_accent": (255, 120, 80),
  "scenes": [
   {"photo": P("02_c"), "title": "Typing ka kaam: *4 galat baatein*", "cap": "Asli vs Fake", "sub": "Pehle ye jaano, phir shuru karo",
    "tts": "घर बैठे [typing] का काम ढूँढ रहे हो? पहले ये चार ग़लत बातें जान लो, वरना पैसे डूब सकते हैं।",
    "say": "Ghar baithe typing ka kaam dhoondh rahe ho? Pehle ye 4 galat baatein jaan lo, warna paise doob sakte hain."},
   {"photo": P("02_a"), "badge": "1", "title": "Galat: *fees do*, kaam milega", "cap": "Fees maange = ruk jao", "sub": "Asli kaam dene wala paise nahi maangta",
    "tts": "पहली ग़लत बात: [registration fees] दो, तो काम मिलेगा। सच ये है, असली काम देने वाला पहले पैसे नहीं माँगता।",
    "say": "Pehli galat baat: registration fees do, to kaam milega. Sach ye hai, asli kaam dene wala pehle paise nahi maangta."},
   {"photo": P("02_b"), "badge": "2", "title": "Galat: *speed* ki zaroorat nahi", "cap": "Speed + sahi spelling", "sub": "Free typing test se roz practice",
    "tts": "दूसरी: [speed] की ज़रूरत नहीं। सच, अच्छी [speed] और सही [spelling] ही आपकी पहचान है। [free typing test] से रोज़ [practice] करो।",
    "say": "Doosri: speed ki zaroorat nahi. Sach, achhi speed aur sahi spelling hi aap ki pehchaan hai. Free typing test se roz practice karo."},
   {"photo": P("02_d"), "badge": "3", "title": "Galat: *copy-paste* se laakhon", "cap": "Ye mehnat ka kaam hai", "sub": "Kamai ki koi guarantee nahi",
    "tts": "तीसरी: सिर्फ़ [copy paste] से लाखों कमाओ। सच, ये मेहनत का काम है, और कमाई की कोई [guarantee] नहीं।",
    "say": "Teesri: sirf copy paste se laakhon kamao. Sach, ye mehnat ka kaam hai, aur kamai ki koi guarantee nahi."},
   {"photo": P("02_e"), "badge": "4", "title": "Galat: kaam *sirf WhatsApp* se", "cap": "Paas ke office bhi", "sub": "Office, coaching, dukaan: typing + Excel",
    "tts": "चौथी: काम सिर्फ़ [WhatsApp group] से मिलता है। सच, पास के ऑफ़िस, कोचिंग और दुकानों को भी, [typing] और [Excel] का काम चाहिए।",
    "say": "Chauthi: kaam sirf WhatsApp group se milta hai. Sach, paas ke office, coaching aur dukaanon ko bhi, typing aur Excel ka kaam chahiye."},
   {"photo": P("02_f"), "title": "*Bonus*: Hindi + Urdu typing", "cap": "Do bhasha = zyada kaam", "sub": "English ke saath ek aur bhasha seekho",
    "tts": "बोनस: हिंदी या उर्दू [typing] भी सीखो। दो भाषा में [typing], मतलब ज़्यादा लोगों का काम।",
    "say": "Bonus: Hindi ya Urdu typing bhi seekho. Do bhasha mein typing, matlab zyada logon ka kaam."},
   {"photo": P("02_c"), "kb": "out", "title": "Aap ki *typing speed* kitni?", "cap": "Comment karo!", "sub": END,
    "tts": "आपकी [typing speed] कितनी है? कमेंट करो, फ़ॉलो करो। और अगर आप भी,",
    "say": "Aap ki typing speed kitni hai? Comment karo, follow karo. Aur agar aap bhi,"},
  ]},
 {"id": "03_Travel_Day14_Nepal", "style": "map", "format": "travel spots (5 jagah)", "mood": "cinematic", "speed": 1.35,
  "category": "ROZ EK MULK • DAY 14", "accent": (255, 120, 90), "captions": True, "cap_accent": (255, 170, 110),
  "scenes": [
   {"photo": P("03_f"), "place": "NEPAL", "title": "Roz Ek Mulk • Day 14: *NEPAL*", "sub": "Pahaad, jheel aur jungle",
    "tts": "रोज़ एक मुल्क, आज डे फ़ोर्टीन: [Nepal]! दुनिया का सबसे ऊँचा पहाड़, झील, और जंगल का गैंडा। चलो!",
    "say": "Roz ek mulk, aaj Day 14: Nepal! Duniya ka sabse ooncha pahaad, jheel, aur jungle ka gainda. Chalo!"},
   {"photo": P("03_c"), "place": "Everest", "title": "1. *Mount Everest*: 8849 m",
    "tts": "पहला: [Mount Everest]। आठ हज़ार आठ सौ उनचास मीटर, दुनिया की सबसे ऊँची चोटी।",
    "say": "Pehla: Mount Everest. 8849 meter, duniya ki sabse oonchi choti."},
   {"photo": P("03_a"), "place": "Kathmandu", "title": "2. *Boudhanath*: safed stupa",
    "tts": "दूसरा: काठमांडू का [Boudhanath Stupa]। दुनिया के सबसे बड़े [stupas] में से एक, और [UNESCO] की लिस्ट में।",
    "say": "Doosra: Kathmandu ka Boudhanath Stupa. Duniya ke sabse bade stupas mein se ek, aur UNESCO ki list mein."},
   {"photo": P("03_e"), "place": "Bhaktapur", "title": "3. *Bhaktapur* Durbar Square",
    "tts": "तीसरा: [Bhaktapur Durbar Square]। लकड़ी की नक़्क़ाशी वाले पुराने महल, जैसे पुराना शहर ज़िंदा हो।",
    "say": "Teesra: Bhaktapur Durbar Square. Lakdi ki nakkaashi wale purane mahal, jaise purana shehar zinda ho."},
   {"photo": P("03_b"), "place": "Pokhara", "title": "4. *Pokhara*: Phewa jheel",
    "tts": "चौथा: [Pokhara] की [Phewa] झील। नाव में बैठो, और सामने बर्फ़ीले पहाड़ देखो।",
    "say": "Chautha: Pokhara ki Phewa jheel. Naav mein baitho, aur saamne barfile pahaad dekho."},
   {"photo": P("03_d"), "place": "Chitwan", "title": "5. *Chitwan*: ek seeng wala gainda",
    "tts": "पाँचवाँ: [Chitwan National Park]। जीप सफ़ारी में एक सींग वाला गैंडा, और क़िस्मत हो तो बाघ भी।",
    "say": "Paanchvaan: Chitwan National Park. Jeep safari mein ek seeng wala gainda, aur kismat ho to baagh bhi."},
   {"photo": P("03_f"), "kb": "out", "title": "Day 15 ke liye *kaunsa desh*?",
    "tts": "डे फ़िफ़्टीन के लिए कौन सा देश? कमेंट करो, फ़ॉलो करो। कल फिर,",
    "say": "Day 15 ke liye kaunsa desh? Comment karo, follow karo. Kal phir,"},
  ]},
 {"id": "04_Trending_Canva_Cora_AI", "style": "fullbleed", "format": "news explainer (3 features)", "mood": "tense", "speed": 1.31,
  "category": "TRENDING • CANVA CORA", "accent": (170, 120, 255), "captions": True, "cap_accent": (190, 150, 255),
  "scenes": [
   {"photo": P("04_f"), "title": "Canva ka *naya AI*: Cora", "sub": "8 Dec se • free users ko bhi",
    "tts": "[Canva] में आया नया ए आई, [Cora]! एक लाइन लिखो, और पूरा [design] तैयार। [free] वालों को भी!",
    "say": "Canva mein aaya naya AI, Cora! Ek line likho, aur poora design taiyaar. Free walon ko bhi!"},
   {"photo": P("04_b"), "title": "*Cora* kya hai?", "sub": "Ek chat se PPT, poster, post, website",
    "tts": "[Cora], [Canva] का नया [design agent] है। एक चैट से [presentation], [poster], [social media post], और [website] बना देता है।",
    "say": "Cora, Canva ka naya design agent hai. Ek chat se presentation, poster, social media post, aur website bana deta hai."},
   {"photo": P("04_d"), "badge": "1", "title": "Ek brief, *poora set*", "sub": "\"Meri chai ki dukaan: menu, card, website\"",
    "tts": "पहला कमाल: एक [brief] दो, जैसे, मेरी चाय की दुकान के लिए [menu], [business card] और [website] बनाओ। [Cora] पूरा सेट बनाएगा।",
    "say": "Pehla kamaal: ek brief do, jaise, meri chai ki dukaan ke liye menu, business card aur website banao. Cora poora set banaayega."},
   {"photo": P("02_c"), "badge": "2", "title": "Sab kuch *edit* ho sakta hai", "sub": "Sirf ek headline ya ek photo badlo",
    "tts": "दूसरा: सब कुछ [editable] है। पूरा [design] दोबारा नहीं, बस एक [headline] या एक फ़ोटो बदलो।",
    "say": "Doosra: sab kuch editable hai. Poora design dobara nahi, bas ek headline ya ek photo badlo."},
   {"photo": P("04_c"), "badge": "3", "title": "*Brand Kit* khud banaye", "sub": "Website ya PDF se rang + fonts",
    "tts": "तीसरा: [brand kit] नहीं है? [Cora] आपकी [website] या [PDF] से, रंग और [fonts] निकाल कर, [brand kit] बना देता है।",
    "say": "Teesra: brand kit nahi hai? Cora aap ki website ya PDF se, rang aur fonts nikaal kar, brand kit bana deta hai."},
   {"photo": P("02_e"), "title": "*Free* mein milega?", "sub": "Haan, limit ke saath • dheere dheere sab ko",
    "tts": "[Free] और [Pro], दोनों को मिल रहा है, [India] पहली लहर में है। ये धीरे धीरे आ रहा है, और [free] में [limit] है।",
    "say": "Free aur Pro, dono ko mil raha hai, India pehli lehar mein hai. Ye dheere dheere aa raha hai, aur free mein limit hai."},
   {"photo": P("04_f"), "kb": "out", "title": "Aap *kya banaoge*?", "sub": END,
    "tts": "आप [Cora] से सबसे पहले क्या बनाओगे? कमेंट करो, फ़ॉलो करो। क्योंकि अब,",
    "say": "Aap Cora se sabse pehle kya banaoge? Comment karo, follow karo. Kyunki ab,"},
  ]},
 {"id": "05_AITools_Day10_Adobe_Enhance_Speech", "style": "countdown", "format": "step-by-step + free plan (series)", "mood": "playful", "speed": 1.30,
  "category": "30 DIN 30 AI TOOLS • DAY 10", "accent": (255, 70, 70), "panel": (30, 12, 14), "captions": True, "cap_accent": (255, 120, 110),
  "scenes": [
   {"photo": P("05_a"), "big": "10", "title": "Day 10: *Enhance Speech*", "sub": "Adobe Podcast • free account",
    "tts": "फ़ोन की शोर वाली [recording], एक क्लिक में [studio] जैसी साफ़ आवाज़! तीस दिन, तीस ए आई टूल्स, आज डे टेन: [Adobe Enhance Speech]।",
    "say": "Phone ki shor wali recording, ek click mein studio jaisi saaf awaaz! 30 din, 30 AI tools, aaj Day 10: Adobe Enhance Speech."},
   {"photo": P("05_b"), "badge": "1", "title": "*Website* kholo", "sub": "Adobe Podcast » Enhance Speech",
    "tts": "स्टेप एक: [browser] में [Adobe Podcast] की [website] खोलो, और [Enhance Speech] चुनो। [free Adobe account] काफ़ी है।",
    "say": "Step ek: browser mein Adobe Podcast ki website kholo, aur Enhance Speech chuno. Free Adobe account kaafi hai."},
   {"photo": P("05_c"), "badge": "2", "title": "*Recording* daalo", "sub": "MP3, WAV, M4A • awaaz wali file",
    "tts": "स्टेप दो: अपनी [audio file] डालो, जैसे फ़ोन की [voice recording], या [MP3]।",
    "say": "Step do: apni audio file daalo, jaise phone ki voice recording, ya MP3."},
   {"photo": P("05_d"), "badge": "3", "title": "Saaf file *download*", "sub": "Peeche ka shor + goonj kam",
    "tts": "स्टेप तीन: कुछ सेकंड रुको, ए आई पीछे का शोर और गूँज कम कर देगा। फिर साफ़ [file] [download] करो।",
    "say": "Step teen: kuch second ruko, AI peeche ka shor aur goonj kam kar dega. Phir saaf file download karo."},
   {"photo": P("05_f"), "big": "?", "title": "*Kis kaam* ka?", "sub": "Reels voice-over • online class • YouTube",
    "tts": "किसके काम का? [Reels] का [voice over], [online class], या [YouTube video] की आवाज़।",
    "say": "Kis ke kaam ka? Reels ka voice over, online class, ya YouTube video ki awaaz."},
   {"photo": P("05_b"), "kb": "left", "big": "!", "title": "*Free* mein limit", "sub": "Roz limited minute • video file = paid",
    "tts": "[Free] में रोज़ की [limit] है, और [video file] वाला [option] पैसे वाला है। बहुत ख़राब [recording] पूरी तरह ठीक नहीं होती।",
    "say": "Free mein roz ki limit hai, aur video file wala option paise wala hai. Bahut kharaab recording poori tarah theek nahi hoti."},
   {"photo": P("05_a"), "kb": "out", "title": "Aap kya *record* karte ho?", "sub": END,
    "tts": "आप किस चीज़ की [recording] करते हो? कमेंट करो, फ़ॉलो करो, कल डे इलेवन। और अगर आपकी भी,",
    "say": "Aap kis cheez ki recording karte ho? Comment karo, follow karo, kal Day 11. Aur agar aap ki bhi,"},
  ]},
]

# structure check: say must mirror tts sentences/commas
if __name__ == "__main__":
    import re
    sp = lambda t: [len(re.split(r"(?<=,)\s*", s.strip())) for s in re.split(r"(?<=[।?!\.])\s+", t.strip()) if s.strip()]
    for v in VIDEOS:
        for i, sc in enumerate(v["scenes"]):
            a, b = sp(sc["tts"]), sp(sc["say"])
            if a != b: print("MISMATCH", v["id"], i, a, b)
            if not os.path.exists(os.path.join(PHOTO_DIR, sc["photo"])): print("NO PHOTO", sc["photo"])
    print("checked")
