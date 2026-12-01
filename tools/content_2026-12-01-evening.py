# 2026-12-01 evening extra (India prime time) — 3 Shorts
DATE = "2026-12-01"
PHOTO_DIR = "photos"
def P(s): return f"hs_{DATE}_{s}.jpg"
_C = {
 "e1_1": ("www.Pixel.la Free Stock Photos", "CC0"), "e1_2": ("Alexander Grey", "CC0"), "e1_3": ("Angelina Litvin", "CC0"),
 "e1_4": ("KiloCharlieLima", "CC BY-SA 4.0"), "e2_1": ("chuttersnap", "CC0"), "e2_2": ("Juha Suoranta", "CC BY-SA 3.0"),
 "e2_3": ("Jan Kahanek", "CC0"), "e3_3": ("Damian Patkowski", "CC0"), "e3_4": ("Basile Morin", "CC BY-SA 4.0"),
}
CREDITS = {P(k): f"Photo: {a} / {l} (Wikimedia Commons)" for k, (a, l) in _C.items()}
END = "Comment karo + Follow karo: Hamza Ameer"
VIDEOS = [
 {"id": "07_AITools_Day1_NotebookLM", "style": "fullbleed", "format": "step-by-step (series)", "mood": "upbeat",
  "category": "30 DIN 30 AI TOOLS • DAY 1", "accent": (120, 220, 255),
  "scenes": [
   {"photo": P("e1_1"), "title": "30 Din 30 AI Tools\nDay 1: *NotebookLM*", "sub": "Google ka free AI notebook",
    "tts": "तीस दिन, तीस ए आई टूल्स। आज डे वन: [NotebookLM]। गूगल का फ़्री ए आई नोटबुक।"},
   {"photo": P("e1_2"), "badge": "1", "title": "Apne *notes / PDF* daalo", "sub": "Notes, PDF ya website ka link",
    "tts": "पहला: अपने नोट्स, पी डी एफ़, या किसी वेबसाइट का लिंक इसमें डालिए।"},
   {"photo": P("e1_3"), "badge": "2", "title": "Sawal poocho, jawab *aap ki files* se", "sub": "Har jawab ke saath source",
    "tts": "दूसरा: सवाल पूछिए। जवाब आपकी अपनी फ़ाइलों से आएगा, और साथ में सोर्स भी दिखेगा।"},
   {"photo": P("e1_4"), "badge": "3", "title": "Notes ko *podcast* banao", "sub": "Audio Overview • Hindi samet 50+ zabanein",
    "tts": "तीसरा: [Audio Overview] दबाइए। आपके नोट्स पॉडकास्ट बन जाएँगे, हिंदी समेत पचास से ज़्यादा ज़बानों में।"},
   {"photo": P("e1_1"), "kb": "out", "title": "Kal Day 2: *kaunsa tool* dekhna hai?", "sub": END,
    "tts": "कल डे टू में कौन सा टूल देखना है? कमेंट कीजिए, और फ़ॉलो कीजिए।"},
  ]},
 {"id": "11_AI_Study_Plan", "style": "chat", "format": "step-by-step", "mood": "chill", "category": "STUDENTS • AI TRICK",
  "accent": (255, 196, 61),
  "scenes": [
   {"photo": P("e2_1"), "title": "Paper sir par? *AI se* 7 din ka study plan", "sub": "Free chatbot, 1 minute",
    "tts": "पेपर सर पर है? ए आई से सात दिन का स्टडी प्लान बनवाइए।"},
   {"photo": P("e2_3"), "title": "Step 1: apni *details* do", "q": "Mera paper 7 din baad hai: Maths, Physics, English. Roz 3 ghante. Plan bana do.",
    "tts": "पहला: किसी भी फ़्री ए आई चैटबॉट को बताइए, कौन से सब्जेक्ट, कितने दिन, और रोज़ कितने घंटे।"},
   {"photo": P("e2_2"), "title": "Step 2: *plan* tayyar", "a": "Din 1: Maths ch 1-2 (2 ghante) + English grammar (1 ghanta). Mushkil chapter pehle...",
    "tts": "दूसरा: ए आई दिन ब दिन टाइम टेबल बना देगा। मुश्किल चैप्टर पहले, आसान बाद में।"},
   {"photo": P("e2_1"), "title": "Step 3: AI se *test* lo", "q": "Physics chapter 3 se mujh se 5 sawal poocho",
    "tts": "तीसरा: कहिए, मुझसे पाँच सवाल पूछो। इस तरह याद किया हुआ पक्का हो जाता है।"},
   {"photo": P("e2_3"), "title": "Bas ek *zaroori* baat", "a": "Plan ko apne syllabus aur teacher ke notes se zaroor milao.",
    "tts": "बस एक बात, प्लान को अपने सिलेबस और टीचर के नोट्स से ज़रूर मिलाइए।"},
   {"photo": P("e2_2"), "title": "Aap ka agla *paper* kaunsa hai?", "sub": END,
    "tts": "आपका अगला पेपर कौन सा है? कमेंट कीजिए, और फ़ॉलो कीजिए।"},
  ]},
 {"id": "12_Career_LinkedIn_AI", "style": "split", "format": "before/after", "mood": "warm", "category": "AI FOR JOBS",
  "accent": (90, 200, 255), "panel": (14, 30, 52),
  "steps": ["Headline", "About section", "Sahi skills", "Sirf sach"],
  "scenes": [
   {"photo": P("e1_3"), "title": "LinkedIn profile *AI se* behtar banao", "sub": "10 minute ka kaam",
    "tts": "लिंक्डइन प्रोफ़ाइल फीकी है? ए आई से दस मिनट में बेहतर बनाइए।"},
   {"photo": P("e3_4"), "badge": "1", "title": "Headline: *pehle vs baad*", "sub": "Pehle: 'Student' » Baad: 'Commerce Graduate | Excel | Accounts'",
    "tts": "पहला: हेडलाइन। ए आई से कहिए, मेरी स्किल्स के साथ हेडलाइन बनाओ।"},
   {"photo": P("e1_1"), "badge": "2", "title": "*About* section likhwao", "sub": "Parhai, skills, goal batao » 3-4 lines",
    "tts": "दूसरा: अबाउट सेक्शन। अपनी पढ़ाई और स्किल्स बताइए, और कहिए, इसे प्रोफ़ेशनल बना दो।"},
   {"photo": P("e2_3"), "badge": "3", "title": "Sahi *skills* chuno", "sub": "Job ad paste karo, AI keywords bataye",
    "tts": "तीसरा: जॉब का ऐड पेस्ट कीजिए, और पूछिए, कौन सी स्किल्स होनी चाहिए।"},
   {"photo": P("e3_4"), "badge": "4", "title": "Sirf *sach* likho", "sub": "Jo skill nahi aati, woh mat likho",
    "tts": "चौथा: सिर्फ़ सच लिखिए। जो स्किल आपको नहीं आती, वो प्रोफ़ाइल में मत डालिए।"},
   {"photo": P("e1_1"), "title": "Aap ki *headline* kya hai?", "sub": END,
    "tts": "आपकी लिंक्डइन हेडलाइन क्या है? कमेंट में लिखिए, और फ़ॉलो कीजिए।"},
  ]},
]
