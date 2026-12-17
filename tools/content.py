# 2026-12-17 — 5 Shorts (voice sentence mode, simple Hindi voice, karaoke captions on all). See make.py docstring.
import json, os
DATE = "2026-12-17"
PHOTO_DIR = "photos"
def P(s): return f"hs_{DATE}_{s}.jpg"

# filename key -> (author, license, commons file page)  (written from the Commons API by the photo step)
META = {k: tuple(v) for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_meta.json"))).items()}
CREDITS = {P(k): f"Photo: {a} / {l} (Wikimedia Commons)" for k, (a, l, u) in META.items()}

END = "Comment karo + Follow karo: Hamza Ameer"

VIDEOS = [
 {"id": "01_AI_Flashcards_Yaad_Pakka", "style": "beforeafter", "format": "before/after + steps", "mood": "upbeat", "speed": 1.32,
  "category": "AI SE PADHAI • FLASHCARDS", "accent": (60, 200, 120), "panel": (10, 26, 20), "captions": True, "cap_accent": (90, 230, 150),
  "scenes": [
   {"photo": P("01_a"), "title": "AI se *flashcards*", "before": "5 baar padha, phir bhi bhool gaye", "after": "10 flashcards, khud ka test", "after_sent": 1,
    "tts": "पढ़ा हुआ सब, पेपर में भूल जाते हो? ए आई से [flashcards] बनाओ, और याद पक्का करो!",
    "say": "Padha hua sab, paper mein bhool jaate ho? AI se flashcards banao, aur yaad pakka karo!"},
   {"photo": P("01_d"), "title": "Step 1: *notes* do", "sub": "Notes ki photo ya PDF » ChatGPT / Gemini",
    "tts": "स्टेप एक: अपने [notes] की [photo] या [PDF], [ChatGPT] या [Gemini] को दो।",
    "say": "Step ek: apne notes ki photo ya PDF, ChatGPT ya Gemini ko do."},
   {"photo": P("01_c"), "title": "Step 2: *ye prompt* likho", "sub": "\"10 flashcards: aage sawal, peeche jawab\"",
    "tts": "स्टेप दो: लिखो, इस [chapter] से दस [flashcards] बनाओ, आगे सवाल, पीछे छोटा जवाब।",
    "say": "Step do: likho, is chapter se 10 flashcards banao, aage sawal, peeche chhota jawab."},
   {"photo": P("01_e"), "title": "Step 3: *quiz* lo", "sub": "\"Ek ek karke poochho, galat wale dobara\"",
    "tts": "स्टेप तीन: बोलो, मुझसे एक एक करके पूछो, और जो ग़लत हो, वो अंत में दोबारा पूछो।",
    "say": "Step teen: bolo, mujh se ek ek karke poochho, aur jo galat ho, wo ant mein dobara poochho."},
   {"photo": P("01_a"), "kb": "left", "title": "*Pehle vs Ab*", "before": "Baar baar padhna, phir bhoolna", "after": "Khud ko test, yaad pakka", "after_sent": 1,
    "tts": "पहले, बस बार बार पढ़ते थे। अब, ख़ुद को [test] करते हो, तो याद ज़्यादा देर तक रहता है।",
    "say": "Pehle, bas baar baar padhte the. Ab, khud ko test karte ho, to yaad zyada der tak rehta hai."},
   {"photo": P("01_f"), "title": "*Dhyaan* rahe", "sub": "Jawab kitaab se milao • roz 10 minute",
    "tts": "ध्यान रहे: ए आई से ग़लती हो सकती है, जवाब किताब से मिलाओ। और रोज़ सिर्फ़ दस मिनट दोहराओ।",
    "say": "Dhyaan rahe: AI se galti ho sakti hai, jawab kitaab se milao. Aur roz sirf 10 minute dohraao."},
   {"photo": P("01_d"), "kb": "out", "title": "Aap ka *sabse mushkil* chapter?", "sub": END,
    "tts": "आपका सबसे मुश्किल [chapter] कौन सा है? कमेंट करो, फ़ॉलो करो। क्योंकि अगर,",
    "say": "Aap ka sabse mushkil chapter kaunsa hai? Comment karo, follow karo. Kyunki agar,"},
  ]},
 {"id": "02_Kamai_Ghar_Se_CV_Banane_Ka_Kaam", "style": "polaroid", "format": "myth vs fact", "mood": "warm", "speed": 1.33,
  "category": "GHAR BAITHE KAMAI • CV KA KAAM", "accent": (230, 120, 40), "paper": (236, 246, 230), "captions": True, "cap_accent": (255, 150, 60),
  "scenes": [
   {"photo": P("02_c"), "title": "Ghar baithe *CV banane* ka kaam", "cap": "4 galat baatein", "sub": "Pehle ye jaan lo!",
    "tts": "ठहरो! घर बैठे [CV] बनाने का काम शुरू करना है? पहले ये चार ग़लत बातें जान लो।",
    "say": "Thehro! Ghar baithe CV banane ka kaam shuru karna hai? Pehle ye 4 galat baatein jaan lo."},
   {"photo": P("02_e"), "badge": "1", "title": "Galat: *badi degree* chahiye", "cap": "Sach: saaf format", "sub": "Sahi spelling + Word ya Google Docs",
    "tts": "पहली ग़लत बात: बड़ी [degree] चाहिए। सच ये है, साफ़ [format], सही [spelling], और [Word] या [Google Docs] आना काफ़ी है।",
    "say": "Pehli galat baat: badi degree chahiye. Sach ye hai, saaf format, sahi spelling, aur Word ya Google Docs aana kaafi hai."},
   {"photo": P("02_b"), "badge": "2", "title": "Galat: *AI copy-paste* kaafi", "cap": "Sach: AI sirf draft", "sub": "Har detail grahak se check karo",
    "tts": "दूसरी: ए आई से [copy paste] काफ़ी है। सच, ए आई बस पहला [draft] देता है, हर बात ग्राहक से [check] करो।",
    "say": "Doosri: AI se copy paste kaafi hai. Sach, AI bas pehla draft deta hai, har baat grahak se check karo."},
   {"photo": P("02_d"), "badge": "3", "title": "Galat: grahak *sirf online*", "cap": "Sach: paas mein bhi", "sub": "Photocopy dukaan • coaching • WhatsApp status",
    "tts": "तीसरी: ग्राहक सिर्फ़ [online] मिलेंगे। सच, पास की [photocopy] दुकान, [coaching], और [WhatsApp status] से भी मिलते हैं।",
    "say": "Teesri: grahak sirf online milenge. Sach, paas ki photocopy dukaan, coaching, aur WhatsApp status se bhi milte hain."},
   {"photo": P("02_f"), "badge": "4", "title": "Galat: *jhootha experience* daal do", "cap": "Sach: sirf sach likho", "sub": "Jhoothi CV = grahak ka nuksaan",
    "tts": "चौथी: झूठा [experience] डाल दो। बिल्कुल नहीं, सिर्फ़ सच लिखो, झूठी [CV] से ग्राहक की नौकरी ख़तरे में पड़ सकती है।",
    "say": "Chauthi: jhootha experience daal do. Bilkul nahi, sirf sach likho, jhoothi CV se grahak ki naukri khatre mein pad sakti hai."},
   {"photo": P("02_c"), "kb": "left", "title": "*Rate* pehle tay karo", "cap": "Kamai ki guarantee nahi", "sub": "Achha kaam = naye grahak",
    "tts": "और हर [CV] का [rate] पहले तय करो। कमाई की कोई [guarantee] नहीं, पर अच्छा काम नए ग्राहक लाता है।",
    "say": "Aur har CV ka rate pehle tay karo. Kamai ki koi guarantee nahi, par achha kaam naye grahak laata hai."},
   {"photo": P("02_e"), "kb": "out", "title": "Aap ne *CV khud* banayi hai?", "cap": "Comment karo!", "sub": END,
    "tts": "आपने कभी अपनी [CV] ख़ुद बनाई है? कमेंट करो, फ़ॉलो करो। और अगर,",
    "say": "Aap ne kabhi apni CV khud banayi hai? Comment karo, follow karo. Aur agar,"},
  ]},
 {"id": "03_Travel_Day16_Bangladesh", "style": "map", "format": "travel spots (5 jagah)", "mood": "cinematic", "speed": 1.34,
  "category": "ROZ EK MULK • DAY 16", "country": "Bangladesh", "accent": (40, 200, 120), "captions": True, "cap_accent": (80, 230, 150),
  "scenes": [
   {"photo": P("03_c"), "title": "Roz Ek Mulk • Day 16: *Bangladesh*",
    "tts": "रोज़ एक मुल्क, आज डे सिक्सटीन: बांग्लादेश! दुनिया का सबसे बड़ा [mangrove] जंगल, और बहुत लंबा समुद्र किनारा। चलो!",
    "say": "Roz ek mulk, aaj Day 16: Bangladesh! Duniya ka sabse bada mangrove jungle, aur bahut lamba samundar kinaara. Chalo!"},
   {"photo": P("03_a"), "place": "Cox's Bazar", "title": "1. *Cox's Bazar*: ~120 km beach",
    "tts": "पहला: [Cox's Bazar]। लगभग एक सौ बीस किलोमीटर लंबा रेतीला किनारा, दुनिया के सबसे लंबे किनारों में से एक।",
    "say": "Pehla: Cox's Bazar. Lagbhag 120 kilometer lamba retila kinaara, duniya ke sabse lambe kinaaron mein se ek."},
   {"photo": P("03_b"), "place": "Sundarbans", "title": "2. *Sundarbans*: tiger ka ghar",
    "tts": "दूसरा: [Sundarbans]। [mangrove] का जंगल, जहाँ [Royal Bengal tiger] रहता है, और ये [UNESCO] की जगह है।",
    "say": "Doosra: Sundarbans. Mangrove ka jungle, jahan Royal Bengal tiger rehta hai, aur ye UNESCO ki jagah hai."},
   {"photo": P("03_c"), "kb": "left", "place": "Dhaka", "title": "3. *Ahsan Manzil*: gulaabi mahal",
    "tts": "तीसरा: [Dhaka] का [Ahsan Manzil]। बूढ़ीगंगा नदी किनारे गुलाबी महल, अब ये [museum] है।",
    "say": "Teesra: Dhaka ka Ahsan Manzil. Boodhiganga nadi kinaare gulaabi mahal, ab ye museum hai."},
   {"photo": P("03_d"), "place": "Sylhet", "title": "4. *Ratargul*: paani wala jungle",
    "tts": "चौथा: [Sylhet] का [Ratargul]। पानी में डूबा जंगल, बारिश के मौसम में नाव से घूमो।",
    "say": "Chautha: Sylhet ka Ratargul. Paani mein dooba jungle, baarish ke mausam mein naav se ghoomo."},
   {"photo": P("03_e"), "place": "Sreemangal", "title": "5. *Sreemangal*: chai ke baagh",
    "tts": "पाँचवाँ: [Sreemangal]। हरे भरे चाय के बाग़, इसे बांग्लादेश की चाय की राजधानी कहते हैं।",
    "say": "Paanchvaan: Sreemangal. Hare bhare chai ke baagh, ise Bangladesh ki chai ki rajdhani kehte hain."},
   {"photo": P("03_f"), "kb": "out", "title": "Day 17 ke liye *kaunsa desh*?",
    "tts": "डे सेवनटीन के लिए कौन सा देश? कमेंट करो, फ़ॉलो करो। कल फिर,",
    "say": "Day 17 ke liye kaunsa desh? Comment karo, follow karo. Kal phir,"},
  ]},
 {"id": "04_Trending_Meta_Muse_AI_Agent_India", "style": "countdown", "format": "top-3 countdown (news)", "mood": "tense", "speed": 1.32,
  "category": "TRENDING • META MUSE", "accent": (60, 140, 255), "panel": (10, 16, 34), "captions": True, "cap_accent": (90, 170, 255),
  "scenes": [
   {"photo": P("04_a"), "big": "AI", "title": "Meta ka *naya AI agent* India mein!", "sub": "Muse • 15 Dec 2026 se • 18+",
    "tts": "[Meta] का नया ए आई [agent], [Muse], भारत में आ गया! ये सिर्फ़ जवाब नहीं देता, आपके काम ख़ुद करता है।",
    "say": "Meta ka naya AI agent, Muse, Bharat mein aa gaya! Ye sirf jawab nahi deta, aap ke kaam khud karta hai."},
   {"photo": P("04_e"), "badge": "3", "title": "*Schedule* aur email", "sub": "Roz ki briefing bhi",
    "tts": "नंबर तीन: ये आपका [schedule] और [email] संभाल सकता है, और रोज़ की [briefing] देता है।",
    "say": "Number teen: ye aap ka schedule aur email sambhaal sakta hai, aur roz ki briefing deta hai."},
   {"photo": P("04_b"), "badge": "2", "title": "*Khana, safar*, shopping", "sub": "Zomato, Swiggy, MakeMyTrip jaise apps",
    "tts": "नंबर दो: खाना मंगाना, [ticket] ढूँढना, [shopping], ये [Zomato], [Swiggy] और [MakeMyTrip] जैसे [apps] से जुड़ता है।",
    "say": "Number do: khana mangaana, ticket dhoondhna, shopping, ye Zomato, Swiggy aur MakeMyTrip jaise apps se judta hai."},
   {"photo": P("04_f"), "badge": "1", "title": "*WhatsApp* mein bhi", "sub": "Alag chat • iPhone app • Android baad mein",
    "tts": "नंबर एक: ये [WhatsApp] में अलग [chat] की तरह मिलता है, और [iPhone] [app] में भी। [Android] बाद में आएगा।",
    "say": "Number ek: ye WhatsApp mein alag chat ki tarah milta hai, aur iPhone app mein bhi. Android baad mein aayega."},
   {"photo": P("04_c"), "title": "*Free* hai ya paid?", "sub": "Basic free • zyada kaam = paid plan",
    "tts": "[free] है? [basic] इस्तेमाल [free] है, ज़्यादा काम के लिए पैसे वाले [plan] हैं।",
    "say": "Free hai? Basic istemaal free hai, zyada kaam ke liye paise wale plan hain."},
   {"photo": P("04_d"), "big": "!", "title": "*Dhyaan* rahe", "sub": "Kharidne se pehle poochhta hai • abhi sirf India",
    "tts": "ध्यान रहे: [email] भेजने या ख़रीदने से पहले ये आपसे पूछता है। और अभी ये सिर्फ़ भारत में है, [Pakistan] में नहीं।",
    "say": "Dhyaan rahe: email bhejne ya khareedne se pehle ye aap se poochhta hai. Aur abhi ye sirf Bharat mein hai, Pakistan mein nahi."},
   {"photo": P("04_a"), "kb": "out", "big": "?", "title": "AI se *kaunsa kaam* karwaoge?", "sub": END,
    "tts": "आप ए आई [agent] से सबसे पहले कौन सा काम करवाओगे? कमेंट करो, फ़ॉलो करो। क्योंकि,",
    "say": "Aap AI agent se sabse pehle kaunsa kaam karwaoge? Comment karo, follow karo. Kyunki,"},
  ]},
 {"id": "05_AITools_Day12_Grammarly", "style": "fullbleed", "format": "step-by-step + free plan (series)", "mood": "playful", "speed": 1.32,
  "category": "30 DIN 30 AI TOOLS • DAY 12", "accent": (40, 200, 170), "captions": True, "cap_accent": (70, 230, 190),
  "scenes": [
   {"photo": P("05_a"), "title": "Day 12: *Grammarly*", "sub": "English ki galti, ek click mein theek",
    "tts": "[English] लिखते वक़्त ग़लती का डर? तीस दिन, तीस ए आई टूल्स, आज डे ट्वेल्व: [Grammarly]!",
    "say": "English likhte waqt galti ka darr? 30 din, 30 AI tools, aaj Day 12: Grammarly!"},
   {"photo": P("02_c"), "badge": "1", "title": "*Free account* banao", "sub": "grammarly.com • Chrome extension ya phone keyboard",
    "tts": "पहला: [grammarly dot com] पर [free account] बनाओ। [Chrome] [extension] लगाओ, या फ़ोन का [keyboard]।",
    "say": "Pehla: grammarly dot com par free account banao. Chrome extension lagao, ya phone ka keyboard."},
   {"photo": P("05_d"), "badge": "2", "title": "Likho, *laal line* dekho", "sub": "Galat spelling + grammar, ek click mein theek",
    "tts": "दूसरा: [email], [CV] या [assignment] लिखो। ग़लत [spelling] और [grammar] के नीचे लाल लाइन आती है, एक [click] में ठीक।",
    "say": "Doosra: email, CV ya assignment likho. Galat spelling aur grammar ke neeche laal line aati hai, ek click mein theek."},
   {"photo": P("05_b"), "badge": "3", "title": "*Tone* bhi pata chalega", "sub": "Baat sakht lagti hai ya friendly?",
    "tts": "तीसरा: ये बताता है कि आपकी बात कैसी लगती है, सख़्त या [friendly]।",
    "say": "Teesra: ye batata hai ki aap ki baat kaisi lagti hai, sakht ya friendly."},
   {"photo": P("05_f"), "title": "*Free* mein kitna?", "sub": "100 AI prompts har mahine • poora rewrite = Pro",
    "tts": "[free] में हर महीने सौ ए आई [prompts] मिलते हैं। पूरा वाक्य दोबारा लिखवाना, पैसे वाले [Pro] में है।",
    "say": "Free mein har mahine 100 AI prompts milte hain. Poora vaakya dobara likhwaana, paise wale Pro mein hai."},
   {"photo": P("05_c"), "title": "*Dhyaan* rahe", "sub": "Har suggestion sahi nahi • khud padh kar bhejo",
    "tts": "ध्यान रहे: हर [suggestion] सही नहीं होता, भेजने से पहले एक बार ख़ुद पढ़ो।",
    "say": "Dhyaan rahe: har suggestion sahi nahi hota, bhejne se pehle ek baar khud padho."},
   {"photo": P("05_a"), "kb": "out", "title": "Aap *English mein* kya likhte ho?", "sub": END,
    "tts": "आप [English] में सबसे ज़्यादा क्या लिखते हो? कमेंट करो, फ़ॉलो करो, कल डे थर्टीन। और अगर,",
    "say": "Aap English mein sabse zyada kya likhte ho? Comment karo, follow karo, kal Day 13. Aur agar,"},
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
