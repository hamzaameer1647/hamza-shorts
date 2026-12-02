# 2026-12-02 — 5 Shorts (quality standard: karaoke captions, SFX, instant hook frame). See make.py docstring.
DATE = "2026-12-02"
PHOTO_DIR = "photos"
def P(s): return f"hs_{DATE}_{s}.jpg"
def E(s): return f"hs_2026-12-01_{s}.jpg"

_C = {
 P("01_2"): ("Olu Eletu", "CC0"), P("01_3"): ("Helloquence", "CC0"),
 P("01_5"): ("Simon Hattinga Verschure", "CC0"), P("01_6"): ("Stephane Magnenat", "CC BY-SA 4.0"),
 P("02_4"): ("Alex Liivet", "CC0"), P("02_5"): ("Dennis Sylvester Hurd", "CC0"), P("02_7"): ("Kiranravikumar", "CC BY-SA 4.0"),
 P("02_9"): ("Connor.delaney6", "CC BY-SA 3.0"), P("02_10"): ("Limoca", "CC BY-SA 3.0"),
 P("03_1"): ("Diego Delso", "CC BY-SA 3.0"), P("03_2"): ("Jorge Lascar", "CC BY 2.0"), P("03_3"): ("Bernard Gagnon", "CC BY-SA 3.0"),
 P("03_4"): ("Mohammad hajeer", "CC BY-SA 4.0"), P("03_5"): ("Arian Zwegers", "CC BY 2.0"),
 P("04_1"): ("Gilles Lambert", "CC0"), P("04_2"): ("Maliha Mannan", "CC0"), P("04_4"): ("Eric Rothermel", "CC0"),
 P("04_5"): ("Annie Spratt", "CC0"), P("04_7"): ("Eder Pozo Perez", "CC0"),
 E("e1_1"): ("www.Pixel.la Free Stock Photos", "CC0"), E("e1_2"): ("Alexander Grey", "CC0"), E("e1_3"): ("Angelina Litvin", "CC0"),
 E("e1_4"): ("KiloCharlieLima", "CC BY-SA 4.0"),
}
CREDITS = {k: f"Photo: {a} / {l} (Wikimedia Commons)" for k, (a, l) in _C.items()}

END = "Comment karo + Follow karo: Hamza Ameer"

VIDEOS = [
 {"id": "01_Career_JobAd_CV_Match", "style": "story", "format": "before/after", "mood": "warm", "category": "AI FOR JOBS",
  "chapter": "AI CV CHECK", "tint": (90, 160, 255), "captions": True, "cap_accent": (255, 214, 60),
  "scenes": [
   {"photo": P("01_3"), "title": "Har job par *ek hi CV?*", "sub": "Ruko! Pehle ye 1 minute ka AI check",
    "tts": "हर जॉब पर एक ही सी वी भेजते हो? रुको, पहले ये ए आई चेक करो।",
    "say": "Har job par ek hi CV bhejte ho? Ruko, pehle ye AI check karo."},
   {"photo": P("01_2"), "title": "Step 1: Job ad *copy* karo", "sub": "Khaas taur par 'Requirements' wala hissa",
    "tts": "पहले, जॉब ऐड का पूरा टेक्स्ट कॉपी करो। ख़ास तौर पर रिक्वायरमेंट्स वाला हिस्सा।",
    "say": "Pehle, job ad ka poora text copy karo. Khaas taur par requirements wala hissa."},
   {"photo": P("01_5"), "title": "Step 2: AI se *poocho*", "sub": "\"Meri CV mein is job ke liye kya missing hai?\"",
    "tts": "फिर फ़्री ए आई चैटबॉट में, जॉब ऐड और सी वी डालो। पूछो, क्या मिसिंग है?",
    "say": "Phir free AI chatbot mein, job ad aur CV daalo. Poocho, kya missing hai?"},
   {"photo": P("01_6"), "title": "PEHLE: \"Computer aata hai\"\nAB: *\"Excel: pivot table\"*", "sub": "AI gayab keywords dhoondta hai",
    "tts": "ए आई बताएगा, कौन से कीवर्ड्स ग़ायब हैं। जैसे, एक्सेल में पिवट टेबल।",
    "say": "AI batayega, kaun se keywords ghayab hain. Jaise, Excel mein pivot table."},
   {"photo": P("01_2"), "kb": "right", "title": "Sirf *sach* likho", "sub": "Phone number / address hata kar AI mein daalo",
    "tts": "लेकिन सिर्फ़ सच लिखो। और ए आई में डालने से पहले, फ़ोन नंबर हटा दो।",
    "say": "Lekin sirf sach likho. Aur AI mein daalne se pehle, phone number hata do."},
   {"photo": P("01_3"), "kb": "out", "title": "Aap kis *job* ke liye apply kar rahe ho?", "sub": END,
    "tts": "किस जॉब के लिए अप्लाई कर रहे हो? कमेंट करो, फ़ॉलो करो। अगली बार, हर जॉब पर एक ही सी वी नहीं।",
    "say": "Kis job ke liye apply kar rahe ho? Comment karo, follow karo. Agli baar, har job par ek hi CV nahi."},
  ]},
 {"id": "02_Business_Print_Photocopy", "style": "fullbleed", "format": "Q&A", "mood": "upbeat", "category": "BUSINESS IDEA",
  "accent": (255, 196, 61), "captions": True, "cap_accent": (255, 196, 61),
  "scenes": [
   {"photo": P("02_5"), "title": "Chhota business: *Print + Photocopy*", "sub": "5 sawal, 5 seedhe jawab",
    "tts": "हर मोहल्ले में, रोज़ किसी को प्रिंट चाहिए। फ़ोटोकॉपी सेंटर: पाँच सवाल।",
    "say": "Har mohalle mein, roz kisi ko print chahiye. Photocopy center: paanch sawal."},
   {"photo": P("02_9"), "badge": "1", "title": "Kya *kaam* hota hai?", "sub": "Print, photocopy, binding, lamination",
    "tts": "सवाल एक: काम क्या? प्रिंट, फ़ोटोकॉपी, बाइंडिंग, और लेमिनेशन।",
    "say": "Sawal ek: kaam kya? Print, photocopy, binding, aur lamination."},
   {"photo": P("02_7"), "badge": "2", "title": "Kahan *kholein?*", "sub": "School, college ya daftaron ke paas",
    "tts": "सवाल दो: कहाँ खोलें? स्कूल, कॉलेज, या दफ़्तरों के पास।",
    "say": "Sawal do: kahan kholein? School, college, ya daftaron ke paas."},
   {"photo": P("02_4"), "badge": "3", "title": "Kya *saman* chahiye?", "sub": "Printer-copier + computer • baad mein binding machine",
    "tts": "सवाल तीन: सामान क्या? प्रिंटर कॉपियर, और कंप्यूटर।",
    "say": "Sawal teen: saman kya? Printer copier, aur computer."},
   {"photo": P("02_10"), "badge": "4", "title": "Aur kya *jorein?*", "sub": "Online form + CV typing",
    "tts": "सवाल चार: और क्या जोड़ें? ऑनलाइन फ़ॉर्म, और सी वी टाइपिंग।",
    "say": "Sawal chaar: aur kya jorein? Online form, aur CV typing."},
   {"photo": P("02_9"), "kb": "out", "badge": "5", "title": "Kitna *faida?*", "sub": "Jagah + mehnat par • koi guarantee nahi",
    "tts": "सवाल पाँच: फ़ायदा कितना? जगह और मेहनत पर, कोई गारंटी नहीं।",
    "say": "Sawal paanch: faida kitna? Jagah aur mehnat par, koi guarantee nahi."},
   {"photo": P("02_5"), "kb": "out", "title": "Aap ke mohalle mein *kitni* dukanein?", "sub": END,
    "tts": "आपके मोहल्ले में कितनी दुकानें? कमेंट करो, फ़ॉलो करो। हर मोहल्ले में, रोज़ किसी को प्रिंट चाहिए।",
    "say": "Aap ke mohalle mein kitni dukanein? Comment karo, follow karo. Har mohalle mein, roz kisi ko print chahiye."},
  ]},
 {"id": "03_Travel_Day5_Jordan", "style": "polaroid", "format": "travel-spots", "mood": "cinematic", "category": "ROZ EK MULK • DAY 5",
  "accent": (230, 120, 70), "paper": (245, 233, 214), "captions": True, "cap_accent": (255, 170, 60),
  "scenes": [
   {"photo": P("03_1"), "cap": "Jordan (Urdun)", "title": "Roz Ek Mulk • Day 5\n*JORDAN*", "sub": "Petra • Wadi Rum • Dead Sea • Amman",
    "tts": "रोज़ एक मुल्क, आज डे फ़ाइव: जॉर्डन। पहाड़ काट कर बना शहर!",
    "say": "Roz ek mulk, aaj Day 5: Jordan. Pahaar kaat kar bana shehar!"},
   {"photo": P("03_1"), "kb": "up", "badge": "1", "cap": "Petra", "title": "*Petra* ka Khazana", "sub": "Gulabi chattan mein tarashi imarat",
    "tts": "पहला: पेट्रा का ख़ज़ाना, गुलाबी चट्टान में तराशा हुआ।",
    "say": "Pehla: Petra ka Khazana, gulabi chattan mein tarasha hua."},
   {"photo": P("03_2"), "badge": "2", "cap": "Wadi Rum", "title": "*Wadi Rum* registan", "sub": "Laal ret aur oonche pahaar",
    "tts": "दूसरा: वादी रम। लाल रेत, ऊँचे पहाड़, और ऊँटों का सफ़र।",
    "say": "Doosra: Wadi Rum. Laal ret, oonche pahaar, aur oonton ka safar."},
   {"photo": P("03_3"), "badge": "3", "cap": "Dead Sea", "title": "*Dead Sea*: aap doobte nahi!", "sub": "Zameen par sab se neechi jagah",
    "tts": "तीसरा: डेड सी। इतना नमकीन पानी, कि आप डूबते नहीं।",
    "say": "Teesra: Dead Sea. Itna namkeen paani, ke aap doobte nahi."},
   {"photo": P("03_4"), "badge": "4", "cap": "Amman", "title": "Amman *Citadel*", "sub": "Purane Roman sutoon, shehar ke beech",
    "tts": "चौथा: अम्मान का क़िला। शहर के बीच, पुराने रोमन सुतून।",
    "say": "Chautha: Amman ka qila. Shehar ke beech, purane Roman sutoon."},
   {"photo": P("03_5"), "cap": "Jerash", "title": "Bonus: *Jerash*", "sub": "Poora Roman shehar + oval chowk",
    "tts": "बोनस: जरश। पूरा रोमन शहर, और उसका ओवल चौक।",
    "say": "Bonus: Jerash. Poora Roman shehar, aur us ka oval chowk."},
   {"photo": P("03_2"), "kb": "out", "cap": "Day 6?", "title": "Day 6 ke liye kaunsa *mulk?*", "sub": END,
    "tts": "डे सिक्स के लिए कौन सा मुल्क? कमेंट करो, फ़ॉलो करो। रोज़ एक मुल्क, कल नया सफ़र।",
    "say": "Day 6 ke liye kaunsa mulk? Comment karo, follow karo. Roz ek mulk, kal naya safar."},
  ]},
 {"id": "04_Trending_WhatsApp_Schedule", "style": "news", "format": "news explainer", "mood": "upbeat", "category": "TRENDING",
  "accent": (37, 211, 102), "panel": (10, 18, 16), "tag": "TRENDING • NAYA FEATURE", "captions": True, "cap_accent": (80, 235, 130),
  "ticker": "WhatsApp Scheduled Messages  •  10 minute se 14 din tak  •  Chat + Group  •  Text, photo, video  •  Hamza Ameer",
  "scenes": [
   {"photo": P("04_5"), "title": "WhatsApp: message ab *schedule* karo", "sub": "Naya feature • rollout shuru",
    "tts": "रात बारह बजे की विश, पर नींद आ रही है? व्हाट्सऐप का नया फ़ीचर, मैसेज ख़ुद भेजेगा।",
    "say": "Raat barah baje ki wish, par neend aa rahi hai? WhatsApp ka naya feature, message khud bhejega."},
   {"photo": P("04_2"), "badge": "1", "title": "Message likho, *Send dabaye rakho*", "sub": "Phir date + time chuno",
    "tts": "तरीक़ा: मैसेज लिखो, और सेंड बटन दबाए रखो। फिर तारीख़ और टाइम चुनो।",
    "say": "Tareeqa: message likho, aur send button dabaye rakho. Phir tareekh aur time chuno."},
   {"photo": P("04_4"), "badge": "2", "title": "*10 minute* se *14 din* tak", "sub": "Akeli chat aur group dono mein",
    "tts": "दस मिनट से लेकर, चौदह दिन आगे तक। अकेली चैट और ग्रुप, दोनों में।",
    "say": "Das minute se lekar, chaudah din aage tak. Akeli chat aur group, dono mein."},
   {"photo": P("04_7"), "badge": "3", "title": "Phone *band*? Message phir bhi jayega", "sub": "Text, photo aur video • encrypted",
    "tts": "फ़ोन बंद हो, तब भी मैसेज पहुँचेगा। टेक्स्ट, फ़ोटो, वीडियो, सब।",
    "say": "Phone band ho, tab bhi message pahunchega. Text, photo, video, sab."},
   {"photo": P("04_1"), "title": "Nazar nahi aaya? *Update* karo", "sub": "Sab tak aane wale hafton mein",
    "tts": "नहीं दिख रहा? ऐप अपडेट करो। ये आने वाले हफ़्तों में, सब तक पहुँचेगा।",
    "say": "Nahi dikh raha? App update karo. Ye aane wale hafton mein, sab tak pahunchega."},
   {"photo": P("04_5"), "kb": "out", "title": "Pehla message *kise* schedule karoge?", "sub": END,
    "tts": "आप पहले किसे शेड्यूल करोगे? कमेंट करो, फ़ॉलो करो। अगली बार, रात बारह बजे की विश, ख़ुद जाएगी।",
    "say": "Aap pehle kise schedule karoge? Comment karo, follow karo. Agli baar, raat barah baje ki wish, khud jayegi."},
  ]},
 {"id": "05_AITools_Day1_NotebookLM", "style": "fullbleed", "format": "step-by-step (series)", "mood": "chill",
  "category": "30 DIN 30 AI TOOLS • DAY 1", "accent": (120, 220, 255), "captions": True, "cap_accent": (120, 220, 255),
  "scenes": [
   {"photo": E("e1_1"), "title": "30 Din 30 AI Tools\nDay 1: *NotebookLM*", "sub": "Google ka free AI notebook",
    "tts": "पढ़ाई के नोट्स, अब पॉडकास्ट बन जाएँगे। तीस दिन, तीस ए आई टूल्स, आज डे वन: [NotebookLM]।",
    "say": "Parhai ke notes, ab podcast ban jayenge. 30 din, 30 AI tools, aaj Day 1: NotebookLM."},
   {"photo": E("e1_2"), "badge": "1", "title": "Apne *notes / PDF* daalo", "sub": "Notes, PDF ya website ka link",
    "tts": "पहला: अपने नोट्स, पी डी एफ़, या किसी वेबसाइट का लिंक इसमें डालो।",
    "say": "Pehla: apne notes, PDF, ya kisi website ka link is mein daalo."},
   {"photo": E("e1_3"), "badge": "2", "title": "Jawab *aap ki files* se", "sub": "Har jawab ke saath source",
    "tts": "दूसरा: सवाल पूछो। जवाब आपकी अपनी फ़ाइलों से आएगा, और साथ में सोर्स भी दिखेगा।",
    "say": "Doosra: sawal poocho. Jawab aap ki apni files se aayega, aur saath mein source bhi dikhega."},
   {"photo": E("e1_4"), "badge": "3", "title": "Notes ko *podcast* banao", "sub": "Audio Overview • Hindi samet 50+ zabanein",
    "tts": "तीसरा: [Audio Overview] दबाओ। आपके नोट्स पॉडकास्ट बन जाएँगे, हिंदी समेत पचास से ज़्यादा ज़बानों में।",
    "say": "Teesra: Audio Overview dabao. Aap ke notes podcast ban jayenge, Hindi samet pachas se zyada zabanon mein."},
   {"photo": E("e1_1"), "kb": "out", "title": "Kal Day 2: *kaunsa tool?*", "sub": END,
    "tts": "कल डे टू में कौन सा टूल देखना है? कमेंट करो, और फ़ॉलो करो। क्योंकि पढ़ाई के नोट्स, अब पॉडकास्ट बनेंगे।",
    "say": "Kal Day 2 mein kaunsa tool dekhna hai? Comment karo, aur follow karo. Kyunki parhai ke notes, ab podcast banenge."},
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
    print("checked")
