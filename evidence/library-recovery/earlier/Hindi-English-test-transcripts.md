# Hindi–English CPU conversation experiment

## Voice quality
- Kokoro-82M: locally rendered a 119.99-second alternating dialogue in 51.16 seconds (12 turns, 24 kHz mono). Separate full English and Hindi reference renders are both approximately 120 seconds. These three are scripted voice-quality samples, not automatic speech translation.
- Chatterbox Multilingual V3: generated the exact same first two turns as a 13.90-second comparison, 112.83 seconds of generation plus approximately 34.94 seconds cold model load. Both models generated valid 24 kHz audio, but the independent Whisper-small transcript exposed Hindi recognition/pronunciation errors in both. The English comparison was accurately recognized. No subjective human listening score was measured.
- Next quality-focused voice candidate: AI4Bharat Indic Parler-TTS (supports Hindi and English). Gated, not downloaded/tested here. Kokoro is the faster demonstrated CPU TTS option, not a proven quality winner.

## Translation quality
- Tested: faster-whisper-small ASR, Helsinki-NLP Marian (both directions), NLLB-200 distilled 600M, and Whisper direct speech translation to English.
- Marian failed: mistranslated Jaipur as Delhi, 1200 as 1000, dropped clauses and seriously corrupted Hindi-to-English content.
- NLLB from English speech ASR preserved 1200 and 1800, Jaipur and 7:15; some clauses and phrasing were imperfect. NLLB is a noncommercial research model, not selected for a commercial product.
- Hindi ASR exhibited spelling and lexical errors; NLLB translated those errors into unrelated meanings such as “video bath” and “hot tub.” Clean reference text translated substantially better, demonstrating that Hindi speech recognition is a major bottleneck.
- Whisper direct Hindi→English improved several turns (station half an hour early, six in the morning, ₹5,000 budget, water bottle and cap), but confused Hawa Mahal with airport and badly mistranslated the sister/exam turn. This is an experimental translation, NOT ready for production.
- Hybrid audio: English→Hindi uses NLLB from Whisper ASR; Hindi→English uses Whisper direct. No hand corrections to the model outputs. The separate reference audio is the accurate script.
- For next-stage commercial-quality testing, consider an appropriately licensed, stronger Hindi recognizer (AI4Bharat IndicConformer or Whisper large-v3), authorized AI4Bharat IndicTrans2 / Indic-Translate, and natural Hindi/English TTS. Evaluate on consenting real speakers, not just synthetic speech.

Sources:
- https://huggingface.co/hexgrad/Kokoro-82M
- https://huggingface.co/ResembleAI/chatterbox
- https://huggingface.co/ai4bharat/indic-parler-tts
- https://huggingface.co/facebook/nllb-200-distilled-600M
- https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
- https://huggingface.co/Helsinki-NLP/opus-mt-hi-en

## Actual per-turn test evidence

### Turn 1: EN → HI

Script: Hi Arjun! I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at seven fifteen. Does that work for you?

Reference: नमस्ते अर्जुन! शनिवार सुबह जयपुर जाने वाली ट्रेन मिल गई। वह नई दिल्ली से सात बजकर पंद्रह मिनट पर निकलती है। क्या यह समय तुम्हारे लिए ठीक है?

ASR: Hi, Arjun. I finally found a train to Jaipur for Saturday morning. It leaves New Delhi at 7.15. Does that work for you?

Marian: हाय, अग्ननन. मुझे आखिरकार शनिवार सुबह 715 के लिए दिल्ली के लिए एक ट्रेन मिली. यह 715 में नई दिल्ली छोड़ देता है. क्या यह आपके लिए काम करता है?

NLLB from clean source: हैलो अर्जुन, आखिरकार शनिवार सुबह जयपुर की ट्रेन मिल गई। यह नई दिल्ली से सात पंद्रह बजे निकलती है। क्या यह आपके लिए काम करता है?

NLLB from ASR: हैलो अर्जुन, आखिरकार मुझे शनिवार सुबह जयपुर की ट्रेन मिली। यह नई दिल्ली से 7.15 बजे निकलती है। क्या यह आपके लिए काम करता है?

Final experimental output: हैलो अर्जुन, आखिरकार मुझे शनिवार सुबह जयपुर की ट्रेन मिली। यह नई दिल्ली से 7.15 बजे निकलती है। क्या यह आपके लिए काम करता है?

### Turn 2: HI → EN

Script: हाँ, यह समय बिल्कुल ठीक है। बस ध्यान रखना कि हमें स्टेशन पर आधा घंटा पहले पहुँचना है। मैं सुबह छह बजे घर से निकल जाऊँगा।

Reference: Yes, that time is perfect. Just remember we have to reach the station half an hour early. I will leave home at six in the morning.

ASR: आ, यह समय बिलकुल ठीक है, बस द्यान रखना कि हमें स्टेशन पर आदा गंता पहले पहुचना है, मैं सुबहाच छै है, बजे गर से निकल जाूंगा.

Marian: Come on, it's just the right time, just to keep The Rinan that we have to get off the 'Adatra at the station first, I'll get out of the morning, we'll get out of the girls at noon.

NLLB from clean source: Yes, it's perfectly fine. Just keep in mind that we have to arrive at the station half an hour early. I'll be leaving at 6:00 in the morning.

NLLB from ASR: Come on, it 's a good time, just keep in mind that we have to get to the station before Ada Ganta, I 'll be out in the morning.

Final experimental output: Yes, this time is absolutely right. Just keep in mind that we have to reach the station half an hour earlier. I am leaving from home at 6 in the morning.

### Turn 3: EN → HI

Script: Perfect. I checked the hotel too. It's near the old city, and breakfast is included. We don't need to pay anything extra for breakfast.

Reference: बढ़िया। मैंने होटल भी देख लिया है। वह पुराने शहर के पास है और नाश्ता शामिल है। नाश्ते के लिए हमें अलग से कुछ नहीं देना होगा।

ASR: Perfect, I check the hotel too. It's near the old city and breakfast is included. We don't need to pay anything extra for breakfast.

Marian: ठीक है, मैं होटल की भी जाँच. यह पुराने शहर के पास है और नाश्ते शामिल है. हमें नाश्ते के लिए कुछ अतिरिक्त भुगतान करने की जरूरत नहीं है.

NLLB from clean source: मैंने होटल में भी जाँच की, यह पुराने शहर के पास है, और नाश्ता शामिल है. हमें नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

NLLB from ASR: यह पुराने शहर के पास है और नाश्ता शामिल है. हम नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

Final experimental output: यह पुराने शहर के पास है और नाश्ता शामिल है. हम नाश्ता के लिए कुछ भी अतिरिक्त भुगतान करने की जरूरत नहीं है.

### Turn 4: HI → EN

Script: बहुत अच्छा! मैं पहली बार जयपुर जा रहा हूँ। मुझे हवा महल देखना है और वहाँ की मशहूर कचौड़ी भी चखनी है।

Reference: Great! This is my first time visiting Jaipur. I want to see Hawa Mahal and try the famous local kachori as well.

ASR: बहुत अच्छा, मैं पहली बार जैएपृ जारहा हूँ, मुझे हवा महल देखना है, और वहां की मशूर कचोडी भी चकनी है.

Marian: Well, I'm going to fly the first time, I need to look at the air palace, and there's also the morphine shit.

NLLB from clean source: Great! I am going to Jaipur for the first time. I want to see the wind palace and the famous bowl there.

NLLB from ASR: Very well, I'm first time in Jaipur, I want to see the Wind Palace, and the famous Kachodi there.

Final experimental output: Very good! I am going to Jaipur for the first time. I want to see the airport and also the famous Kachori Chakni.

### Turn 5: EN → HI

Script: Absolutely! Let's keep Saturday afternoon free for the market. On Sunday, we can visit Amber Fort before it gets crowded. I'll bring my camera.

Reference: बिल्कुल! शनिवार दोपहर बाज़ार के लिए खाली रखते हैं। रविवार को भीड़ होने से पहले आमेर किला देख सकते हैं। मैं अपना कैमरा लाऊँगी।

ASR: Absolutely. Let's keep Saturday afternoon free for the market. On Sunday, we can visit Amber Fort before it gets crowded. I'll bring my camera.

Marian: ठीक है. चलो शनिवार दोपहर को बाजार के लिए मुक्त रखने के लिए। रविवार, हम एम्बर की भेंट कर सकते हैं इससे पहले कि यह भीड़ हो जाए। मैं अपने कैमरा लाने के लिए ले जाऊँगा।

NLLB from clean source: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें। रविवार को, हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

NLLB from ASR: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें रविवार को हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

Final experimental output: चलो शनिवार की दोपहर को बाजार के लिए खाली रखें रविवार को हम एम्बर किले का दौरा कर सकते हैं इससे पहले कि यह भीड़ हो। मैं अपना कैमरा लाऊंगा।

### Turn 6: HI → EN

Script: ठीक है। लेकिन रविवार दोपहर मुझे अपनी बहन से वीडियो पर बात करनी है। उसकी परीक्षा सोमवार को है, इसलिए मैं उसे शुभकामनाएँ देना चाहता हूँ।

Reference: Okay. But I need to video call my sister on Sunday afternoon. Her exam is on Monday, so I want to wish her good luck.

ASR: तीक है लेकिन रविवार दोपहर मुझे आपनी भहन से वीडियो पर बाथ करनी है, उसकी परिक्षा सुम्वार को है, इसलिये मैं उसे शुबकामनाए देना चाहता हूँ.

Marian: But on Sunday afternoon I have to play on the video you want to play on, his plans to come up, so I want to let him play.

NLLB from clean source: Okay. But on Sunday afternoon I have to talk to my sister on video. Her exam is on Monday, so I want to wish her the best.

NLLB from ASR: I have to take a video bath with my sister-in-law on Sunday afternoon, her exam is for Sumwar, so I want to congratulate her.

Final experimental output: Okay, but Ravivar Dupar wants to talk to his sister about the video. His test is 100 times better, so I want to give him good news.

### Turn 7: EN → HI

Script: Of course, take your time. We can have lunch after your call. I found a small restaurant with vegetarian food and really good reviews.

Reference: ज़रूर, आराम से बात करना। तुम्हारी कॉल के बाद हम दोपहर का खाना खा सकते हैं। मुझे एक छोटा शाकाहारी रेस्तराँ मिला है जिसकी समीक्षाएँ अच्छी हैं।

ASR: Of course, take your time. We can have lunch after your call. I found a small restaurant with vegetarian food and really good reviews.

Marian: हम आपके फोन के बाद दोपहर का खाना खा सकते हैं ।

NLLB from clean source: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

NLLB from ASR: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

Final experimental output: बेशक, अपना समय लें. हम अपने कॉल के बाद दोपहर का भोजन कर सकते हैं. मैं शाकाहारी भोजन और वास्तव में अच्छी समीक्षा के साथ एक छोटे से रेस्तरां मिला.

### Turn 8: HI → EN

Script: वाह, यह तो बहुत बढ़िया है। हमारे पूरे सफर का बजट करीब पाँच हजार रुपये है। क्या टिकट और होटल उसी में आ जाएँगे?

Reference: Wow, that's great. Our budget for the whole trip is around five thousand rupees. Will the tickets and hotel fit within that?

ASR: वाहा यह तो बहुत बड़िया है, हमारे पूरे सफर का बजजत करीब पाँच हजार रुप्ये है, क्या तिकत और होतल उसी में आजाएंगे?

Marian: And it's so great, it's about five thousand like our whole journey, will it be there today?

NLLB from clean source: Wow, that's great. Our entire travel budget is about 5000 rupees. Will tickets and hotels come in the same?

NLLB from ASR: It is so big, the budget of our whole journey is about five thousand rupees, will the tricks and tribulations come to it?

Final experimental output: Wow! This is very good. Our budget for the entire journey is around 5000 rupees. Will the ticket and hotel come in it?

### Turn 9: EN → HI

Script: Yes. The tickets cost twelve hundred rupees, and the hotel is eighteen hundred. That leaves enough for food, local transport, and a few souvenirs.

Reference: हाँ। टिकट बारह सौ रुपये के हैं और होटल अठारह सौ का है। खाना, स्थानीय यात्रा और कुछ यादगार चीज़ें खरीदने के लिए काफ़ी पैसे बचेंगे।

ASR: Yes, the tickets cost 1200 rupees, and the hotel is 1800. That leaves enough for food, local transport, and a few souvenirs.

Marian: जी हाँ, टिकट १,००० रुपए खर्च करते हैं, और होटल १८०० है ।

NLLB from clean source: हां. टिकटों की कीमत 1200 रुपये है, और होटल की कीमत 1800 रुपये है. यह भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

NLLB from ASR: हां, टिकटों की कीमत 1200 रुपये है, और होटल 1800 रुपये है, जो भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

Final experimental output: हां, टिकटों की कीमत 1200 रुपये है, और होटल 1800 रुपये है, जो भोजन, स्थानीय परिवहन और कुछ स्मृति चिन्ह के लिए पर्याप्त है।

### Turn 10: HI → EN

Script: फिर तो चिंता की कोई बात नहीं है। मैं पानी की बोतल और एक छोटा बैग रख लूँगा। मौसम गर्म हुआ तो टोपी भी काम आएगी।

Reference: Then there is nothing to worry about. I'll pack a water bottle and a small bag. A cap will also be useful if it gets hot.

ASR: फिर तो चींता की कोई बात नहीं है, मैं पानी की बोतल और एक चोटा बेग रख लुंगा, मोसम गर्म हुँआ तो तोपी भी काम आएगी.

Marian: Then there's nothing to fly, I'll take a bottle of water and a wound bottle, Motty hot so that it can be used.

NLLB from clean source: Then there is no need to worry. I will keep a water bottle and a small bag. If the weather warms up, the hat will also be useful.

NLLB from ASR: Then don 't worry, I'll put a bottle of water and a hot tub, and if the weather is hot, the cannon will work.

Final experimental output: Then there is nothing to worry about. I will keep a bottle of water and a small bag. The weather is hot, so even a cap will be useful.

### Turn 11: EN → HI

Script: Good idea. One last thing, please don't forget your identity card. The train conductor might ask for it. I'll send you the booking details tonight.

Reference: अच्छा विचार है। एक आखिरी बात, अपना पहचान पत्र मत भूलना। ट्रेन में टिकट जाँचने वाला उसे माँग सकता है। आज रात मैं बुकिंग की जानकारी भेज दूँगी।

ASR: Good idea! One last thing, please don't forget your identity card. The train conductor might ask for it. I'll send you the booking details tonight.

Marian: एक आखिरी बात है, कृपया अपने पहचान कार्ड को मत भूल जाओ. ट्रेन अध्यक्ष इसके लिए पूछ सकता है. मैं तुम्हें आज रात बुकिंग जानकारी भेज देंगे.

NLLB from clean source: एक आखिरी बात, कृपया अपनी पहचान पत्र मत भूलना. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

NLLB from ASR: एक आखिरी बात, कृपया अपना पहचान पत्र न भूलें. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

Final experimental output: एक आखिरी बात, कृपया अपना पहचान पत्र न भूलें. ट्रेन कंडक्टर इसे पूछ सकता है. मैं आपको बुकिंग विवरण आज रात भेज दूंगा.

### Turn 12: HI → EN

Script: बिल्कुल, मैं पहचान पत्र रख लूँगा। यात्रा का इंतज़ार है! शनिवार सुबह स्टेशन पर मिलते हैं। तुम पहुँचो तो मुझे फोन कर देना।

Reference: Definitely, I'll pack my identity card. I am looking forward to the trip! See you at the station Saturday morning. Call me when you arrive.

ASR: बिल्कुल मैं पहेचान पत्र रख्लुंगा यात्रा का इंजार है शनिवार सुभह स्टेशन पर मिलते हैं तुम पहुंचो तो मुझे पहुन कर देना

Marian: Of course I've got a copy of the earlier letter set out on Saturday Suppen Station so you'll get me back here.

NLLB from clean source: Sure, I'll keep my I.D. waiting for the trip. See you at the station on Saturday morning. Call me when you get there.

NLLB from ASR: Well, I'm going to keep an I.D. I'm looking forward to the trip. See you at the Subha station on Saturday.

Final experimental output: Absolutely, I am waiting for you to keep your identity in mind. You can meet me at the station in the morning. If you reach, call me.
