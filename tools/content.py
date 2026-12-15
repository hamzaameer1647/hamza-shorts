# 2026-12-15 — 5 Shorts (voice sentence mode, simple Hindi voice, karaoke captions on all). See make.py docstring.
import json, os
DATE = "2026-12-15"
PHOTO_DIR = "photos"
def P(s): return f"hs_{DATE}_{s}.jpg"

# filename key -> (author, license, commons file page)  (written from the Commons API by the photo step)
META = {k: tuple(v) for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_meta.json"))).items()}
CREDITS = {P(k): f"Photo: {a} / {l} (Wikimedia Commons)" for k, (a, l, u) in META.items()}

END = "Comment karo + Follow karo: Hamza Ameer"

VIDEOS = [
 {"id": "01_Career_AI_Career_Options", "style": "polaroid", "format": "step-by-step + example", "mood": "upbeat", "speed": 1.33,
  "category": "AI SE CAREER • 10TH / 12TH", "accent": (40, 120, 230), "paper": (228, 238, 250), "captions": True, "cap_accent": (90, 180, 255),
  "scenes": [
   {"photo": P("01_a"), "title": "10th/12th ke baad *kya karein*?", "cap": "AI se career plan", "sub": "Confusion khatam, bas 3 step",
    "tts": "दसवीं या बारहवीं के बाद क्या करें, समझ नहीं आ रहा? ए आई से अपने लिए [career] के रास्ते ढूँढो, बस तीन [step] में!",
    "say": "10vi ya 12vi ke baad kya karein, samajh nahi aa raha? AI se apne liye career ke raaste dhoondho, bas 3 step mein!"},
   {"photo": P("01_d"), "badge": "1", "title": "Step 1: *apne baare mein* batao", "cap": "Pasand + marks", "sub": "ChatGPT ya Gemini, dono free",
    "tts": "स्टेप एक: [ChatGPT] या [Gemini] को अपने बारे में बताओ। कौन से [subject] पसंद हैं, और किसमें [marks] अच्छे हैं।",
    "say": "Step ek: ChatGPT ya Gemini ko apne baare mein batao. Kaunse subject pasand hain, aur kis mein marks achhe hain."},
   {"photo": P("01_e"), "badge": "2", "title": "Step 2: *ye prompt* likho", "cap": "5 career options", "sub": "\"Har ek ka course aur saal batao\"",
    "tts": "स्टेप दो: लिखो, मेरे लिए पाँच [career options] बताओ, हर एक का [course] और कितने साल।",
    "say": "Step do: likho, mere liye 5 career options batao, har ek ka course aur kitne saal."},
   {"photo": P("01_c"), "title": "Example: *computer pasand*?", "cap": "Aise options milenge", "sub": "BCA • Web design • Data analyst",
    "tts": "जैसे, आपको [computer] पसंद है और [maths] ठीक है। ए आई बता सकता है, [BCA], [web design], या [data analyst] का रास्ता।",
    "say": "Jaise, aap ko computer pasand hai aur maths theek hai. AI bata sakta hai, BCA, web design, ya data analyst ka raasta."},
   {"photo": P("01_f"), "badge": "3", "title": "Step 3: *roadmap* banwao", "cap": "Har hafte kya seekhein", "sub": "\"Mujhe 3 mahine ka plan do\"",
    "tts": "स्टेप तीन: जो [option] पसंद आए, बोलो, मुझे तीन महीने का [plan] दो, हर हफ़्ते क्या सीखूँ।",
    "say": "Step teen: jo option pasand aaye, bolo, mujhe 3 mahine ka plan do, har hafte kya seekhoon."},
   {"photo": P("01_b"), "title": "*Dhyaan* rahe", "cap": "AI sirf salah deta hai", "sub": "College, fees, admission: official site + teacher",
    "tts": "ध्यान रहे: ए आई सिर्फ़ सलाह देता है। [college] और [fees] की बात, [official website] और [teacher] से पक्की करो।",
    "say": "Dhyaan rahe: AI sirf salah deta hai. College aur fees ki baat, official website aur teacher se pakki karo."},
   {"photo": P("01_a"), "kb": "out", "title": "Aap ko *kaunsa subject* pasand?", "cap": "Comment karo!", "sub": END,
    "tts": "आपको कौन सा [subject] सबसे ज़्यादा पसंद है? कमेंट करो, फ़ॉलो करो। और अगर अभी भी सोच रहे हो,",
    "say": "Aap ko kaunsa subject sabse zyada pasand hai? Comment karo, follow karo. Aur agar abhi bhi soch rahe ho,"},
  ]},
 {"id": "02_Business_Ghar_Se_Silai_Alteration", "style": "fullbleed", "format": "Q&A (5 sawal)", "mood": "warm", "speed": 1.30,
  "category": "CHHOTA BUSINESS • SILAI", "accent": (255, 105, 150), "captions": True, "cap_accent": (255, 130, 170),
  "scenes": [
   {"photo": P("02_a"), "title": "Ghar se *silai ka kaam*", "sub": "Shaadi season • alteration ki maang",
    "tts": "शादी का [season] है, और हर घर में कपड़े छोटे बड़े करवाने हैं! सिलाई आती है, तो घर से काम शुरू करो।",
    "say": "Shaadi ka season hai, aur har ghar mein kapde chhote bade karwaane hain! Silai aati hai, to ghar se kaam shuru karo."},
   {"photo": P("02_b"), "badge": "1", "title": "*Kya chahiye*?", "sub": "Silai machine • kainchi • inch tape • dhaaga",
    "tts": "पहला सवाल: क्या चाहिए? एक सिलाई मशीन, कैंची, [inch tape] और धागा। घर का एक कोना काफ़ी है।",
    "say": "Pehla sawal: kya chahiye? Ek silai machine, kainchi, inch tape aur dhaaga. Ghar ka ek kona kaafi hai."},
   {"photo": P("02_e"), "badge": "2", "title": "*Kaunsa kaam* pehle?", "sub": "Alteration: fitting, lambaai, button, zip",
    "tts": "दूसरा: कौन सा काम पहले? [alteration] से शुरू करो, जैसे [fitting] ठीक करना, लंबाई कम करना, [button] और [zip] बदलना।",
    "say": "Doosra: kaunsa kaam pehle? Alteration se shuru karo, jaise fitting theek karna, lambaai kam karna, button aur zip badalna."},
   {"photo": P("02_d"), "badge": "3", "title": "*Grahak* kahan se?", "sub": "Padosi • WhatsApp status • kapde ki dukaan",
    "tts": "तीसरा: ग्राहक कहाँ से? पड़ोसी, [WhatsApp status], और पास की कपड़े की दुकानें।",
    "say": "Teesra: grahak kahan se? Padosi, WhatsApp status, aur paas ki kapde ki dukaanein."},
   {"photo": P("02_c"), "badge": "4", "title": "*Rate* kaise rakhein?", "sub": "Har kaam ka rate pehle bata do",
    "tts": "चौथा: [rate] कैसे रखें? पास के [tailors] के [rate] देखो, और हर काम का [rate] पहले बता दो।",
    "say": "Chautha: rate kaise rakhein? Paas ke tailors ke rate dekho, aur har kaam ka rate pehle bata do."},
   {"photo": P("02_f"), "badge": "5", "title": "*Kamai* kitni?", "sub": "Koi guarantee nahi • time par delivery = naam",
    "tts": "पाँचवाँ: कमाई कितनी? इसकी कोई [guarantee] नहीं, ये आपके काम पर है। पर समय पर [delivery] और साफ़ सिलाई से, ग्राहक दोबारा आते हैं।",
    "say": "Paanchvaan: kamai kitni? Is ki koi guarantee nahi, ye aap ke kaam par hai. Par samay par delivery aur saaf silai se, grahak dobara aate hain."},
   {"photo": P("02_a"), "kb": "out", "title": "Aap ko *silai aati* hai?", "sub": END,
    "tts": "आपको सिलाई आती है, या सीखनी है? कमेंट करो, फ़ॉलो करो। क्योंकि,",
    "say": "Aap ko silai aati hai, ya seekhni hai? Comment karo, follow karo. Kyunki,"},
  ]},
 {"id": "03_Travel_Day15_Bhutan", "style": "filmstrip", "format": "travel spots (5 jagah)", "mood": "cinematic", "speed": 1.36,
  "category": "ROZ EK MULK • DAY 15", "country": "Bhutan", "accent": (255, 190, 60), "captions": True, "cap_accent": (255, 200, 80),
  "scenes": [
   {"photo": P("03_a"), "title": "Roz Ek Mulk • Day 15: *Bhutan*",
    "tts": "रोज़ एक मुल्क, आज डे फ़िफ़्टीन: [Bhutan]! चट्टान पर बनी [monastery], और रंग बिरंगे झंडे। चलो!",
    "say": "Roz ek mulk, aaj Day 15: Bhutan! Chattan par bani monastery, aur rang birange jhande. Chalo!"},
   {"photo": P("03_g"), "place": "Paro", "title": "1. *Tiger's Nest*: chattan par",
    "tts": "पहला: [Paro] का [Tiger's Nest]। क़रीब तीन हज़ार मीटर ऊँचाई पर, चट्टान से चिपकी [monastery]।",
    "say": "Pehla: Paro ka Tiger's Nest. Kareeb 3000 meter oonchai par, chattan se chipki monastery."},
   {"photo": P("03_b"), "place": "Punakha", "title": "2. *Punakha Dzong*: nadi kinaare",
    "tts": "दूसरा: [Punakha Dzong]। दो नदियों के संगम पर बना, लगभग चार सौ साल पुराना महल, और बसंत में बैंगनी फूल।",
    "say": "Doosra: Punakha Dzong. Do nadiyon ke sangam par bana, lagbhag 400 saal purana mahal, aur basant mein baingani phool."},
   {"photo": P("03_c"), "place": "Dochula", "title": "3. *Dochula Pass*: 108 stupe",
    "tts": "तीसरा: [Dochula Pass]। एक सौ आठ छोटे [stupas], और साफ़ मौसम में हिमालय के बर्फ़ीले पहाड़।",
    "say": "Teesra: Dochula Pass. 108 chhote stupas, aur saaf mausam mein Himalaya ke barfile pahaad."},
   {"photo": P("03_d"), "place": "Thimphu", "title": "4. *Tashichho Dzong*",
    "tts": "चौथा: राजधानी [Thimphu] का [Tashichho Dzong]। सफ़ेद दीवारें और लाल छतें, यहीं सरकार के दफ़्तर भी हैं।",
    "say": "Chautha: rajdhani Thimphu ka Tashichho Dzong. Safed deewarein aur laal chhatein, yahin sarkaar ke daftar bhi hain."},
   {"photo": P("03_e"), "place": "Thimphu", "title": "5. *Buddha Dordenma*: 51 m",
    "tts": "पाँचवाँ: [Buddha Dordenma]। पहाड़ी पर इक्यावन मीटर ऊँची सुनहरी मूर्ति, नीचे पूरी घाटी।",
    "say": "Paanchvaan: Buddha Dordenma. Pahaadi par 51 meter oonchi sunehri moorti, neeche poori ghaati."},
   {"photo": P("03_f"), "kb": "out", "title": "Day 16 ke liye *kaunsa desh*?",
    "tts": "डे सिक्सटीन के लिए कौन सा देश? कमेंट करो, फ़ॉलो करो। कल फिर,",
    "say": "Day 16 ke liye kaunsa desh? Comment karo, follow karo. Kal phir,"},
  ]},
 {"id": "04_Trending_ChatGPT_GPT_Live_Voice", "style": "news", "format": "news explainer (3 changes)", "mood": "tense", "speed": 1.30,
  "category": "TRENDING • CHATGPT VOICE", "tag": "TRENDING", "ticker": "11 Dec 2026 se ChatGPT voice = GPT-Live • Advanced + Standard Voice band • free users ko bhi halka model",
  "accent": (40, 210, 160), "panel": (8, 24, 22), "captions": True, "cap_accent": (70, 230, 180),
  "scenes": [
   {"photo": P("04_a"), "title": "ChatGPT ki *awaaz badal gayi*!", "sub": "11 Dec se sirf GPT-Live",
    "tts": "[ChatGPT] की आवाज़ बदल गई! ग्यारह दिसंबर से, हर [voice chat] अब [GPT Live] पर चलती है।",
    "say": "ChatGPT ki awaaz badal gayi! 11 December se, har voice chat ab GPT Live par chalti hai."},
   {"photo": P("04_b"), "badge": "1", "title": "*Purane voice mode* band", "sub": "Advanced + Standard Voice hat gaye",
    "tts": "पहली बात: पुराने [Advanced Voice] और [Standard Voice] हटा दिए गए। आप अपने आप [GPT Live] पर आ जाते हो।",
    "say": "Pehli baat: purane Advanced Voice aur Standard Voice hata diye gaye. Aap apne aap GPT Live par aa jaate ho."},
   {"photo": P("04_c"), "badge": "2", "title": "*Beech mein* bol sakte ho", "sub": "Bolte hue sunta hai • sochne ka time deta hai",
    "tts": "दूसरी: ये बोलते हुए भी सुनता है। आप बीच में टोक सकते हो, और सोचते वक़्त ये चुप रहकर इंतज़ार करता है।",
    "say": "Doosri: ye bolte hue bhi sunta hai. Aap beech mein tok sakte ho, aur sochte waqt ye chup reh kar intezaar karta hai."},
   {"photo": P("04_d"), "badge": "3", "title": "*Free* walon ko bhi", "sub": "Free = halka model • Plus/Go = poora GPT-Live",
    "tts": "तीसरी: [free] वालों को भी मिलता है, पर हल्का [model]। [Plus] और [Go] वालों को पूरा [GPT Live]।",
    "say": "Teesri: free walon ko bhi milta hai, par halka model. Plus aur Go walon ko poora GPT Live."},
   {"photo": P("04_a"), "kb": "left", "title": "*Camera + screen*: abhi purana", "sub": "Video aur screen share abhi Advanced Voice par",
    "tts": "ध्यान रहे: [camera] और [screen share] वाली [voice chat], अभी पुराने [Advanced Voice] पर ही चलती है।",
    "say": "Dhyaan rahe: camera aur screen share wali voice chat, abhi purane Advanced Voice par hi chalti hai."},
   {"photo": P("04_b"), "kb": "right", "title": "*Purani chats* safe", "sub": "History mein hain • Read Aloud bhi wahi",
    "tts": "पुरानी [chats] [history] में रहेंगी, और [Read Aloud] [button] भी वैसा ही है।",
    "say": "Purani chats history mein rahengi, aur Read Aloud button bhi waisa hi hai."},
   {"photo": P("04_c"), "kb": "out", "title": "Aap *bol kar* kya poochhte ho?", "sub": END,
    "tts": "आप [ChatGPT] से बोल कर क्या पूछते हो? कमेंट करो, फ़ॉलो करो। क्योंकि अब,",
    "say": "Aap ChatGPT se bol kar kya poochhte ho? Comment karo, follow karo. Kyunki ab,"},
  ]},
 {"id": "05_AITools_Day11_TurboScribe", "style": "beforeafter", "format": "before/after + steps (series)", "mood": "playful", "speed": 1.33,
  "category": "30 DIN 30 AI TOOLS • DAY 11", "accent": (255, 160, 40), "panel": (30, 20, 8), "captions": True, "cap_accent": (255, 185, 70),
  "scenes": [
   {"photo": P("05_b"), "title": "Day 11: *TurboScribe*", "before": "Lecture sun kar haath se notes", "after": "Recording » poora text", "after_sent": 1,
    "tts": "आधे घंटे का [lecture], और [notes] लिखना मुश्किल? तीस दिन, तीस ए आई टूल्स, आज डे इलेवन: [TurboScribe]!",
    "say": "Aadhe ghante ka lecture, aur notes likhna mushkil? 30 din, 30 AI tools, aaj Day 11: TurboScribe!"},
   {"photo": P("05_e"), "title": "Step 1: *website* kholo", "sub": "turboscribe.ai • Google se sign in",
    "tts": "स्टेप एक: [turboscribe dot ai] खोलो, और [Google account] से [sign in] करो। [credit card] नहीं चाहिए।",
    "say": "Step ek: turboscribe dot ai kholo, aur Google account se sign in karo. Credit card nahi chahiye."},
   {"photo": P("05_c"), "title": "Step 2: *file daalo*", "sub": "MP3, MP4, M4A • bhasha: Hindi ya Urdu",
    "tts": "स्टेप दो: [recording] की [file] डालो, [MP3] या [video] भी, और भाषा चुनो। हिंदी और उर्दू दोनों हैं।",
    "say": "Step do: recording ki file daalo, MP3 ya video bhi, aur bhasha chuno. Hindi aur Urdu dono hain."},
   {"photo": P("05_f"), "title": "*Pehle vs Ab*", "before": "Baar baar rok kar likhna", "after": "Poora text, PDF ya Word mein", "after_sent": 1,
    "tts": "पहले, बार बार [recording] रोक कर लिखते थे। अब, कुछ मिनट में पूरा [text], फिर [PDF] या [Word] में [download] करो।",
    "say": "Pehle, baar baar recording rok kar likhte the. Ab, kuch minute mein poora text, phir PDF ya Word mein download karo."},
   {"photo": P("05_b"), "kb": "left", "title": "*Free* mein kitna?", "sub": "Roz 3 file • har file 30 minute tak",
    "tts": "[free] में रोज़ तीन [files], और हर [file] तीस मिनट तक। बड़ी [files] के लिए पैसे वाला [plan] है।",
    "say": "Free mein roz 3 files, aur har file 30 minute tak. Badi files ke liye paise wala plan hai."},
   {"photo": P("05_e"), "kb": "right", "title": "*Dhyaan* rahe", "sub": "Naam, number khud check • ijaazat se record",
    "tts": "ध्यान रहे: ए आई से ग़लती हो सकती है, नाम और नंबर ख़ुद मिलाओ। और किसी की आवाज़ इजाज़त से ही [record] करो।",
    "say": "Dhyaan rahe: AI se galti ho sakti hai, naam aur number khud milao. Aur kisi ki awaaz ijaazat se hi record karo."},
   {"photo": P("05_c"), "kb": "out", "title": "Aap kya *text* banaoge?", "sub": END,
    "tts": "आप किस [recording] को [text] में बदलोगे? कमेंट करो, फ़ॉलो करो, कल डे ट्वेल्व। और अगर,",
    "say": "Aap kis recording ko text mein badloge? Comment karo, follow karo, kal Day 12. Aur agar,"},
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
