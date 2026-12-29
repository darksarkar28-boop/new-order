# EdgeIn-Omni-2B: ten English audio tests + Mandarin

## Results
Ten different English speech-to-speech cases, 12 English turns, plus one three-turn Mandarin conversation. All ran using the original, unquantized BF16 model and official runtime on CPU. Every model reply was generated from an audio-only user turn; no replacement translator or TTS output. Three English cases were repeated with native-model-generated caller audio (four additional turns). Earlier Flite caller was synthetic, and native caller references are also synthetic. The isolated reply tracks exclude caller audio entirely.
- Official model: https://huggingface.co/EdgeInstant/EdgeIn-Omni-2B (English and Chinese), revision be129bcbf3248bd3144fd6fb69126ea74af5510c, all 46 files / 6,859,261,475 bytes integrity verified.
- Official runtime: https://github.com/EdgeInstant/EdgeIn-Omni-2B revision ce60d86f8f25127a1659fc9dfb05f5825c7750f4; CPU-only PyTorch 2.9.1, Transformers 5.12.1, 8 torch threads.
- All output sample rates 24 kHz; no clips contained measured clipping. Independent faster-whisper-tiny ASR run after generation; not a subjective human listening rating.
- Weights license CC BY-NC-SA 4.0. No real-time duplex/interrupt test.

## English cases (initial run)
| # | Test | Result | Observation |
|--:|---|---|---|
| 01 | Mental arithmetic | Pass | 42 correctly stated; extra explanation. |
| 02 | Numbers and code | Pass | 4072 correctly repeated in order. |
| 03 | Concise explanation | Fail | Answered about a skylark rather than why the sky is blue. |
| 04 | Negation and schedule | Partial | Correctly retained not canceled and Friday 9 AM, but invented current time. |
| 05 | Empathetic response | Pass | Supportive, practical advice to practice aloud. |
| 06 | Ask a follow-up | Pass | Asked for reservation details; did not claim a booking. |
| 07 | Pronunciation of unusual words | Fail | Split Worcestershire and omitted quinoa; pronunciation not established. |
| 08 | Conversation memory | Partial | Remembered locker 36 but changed purple to black. |
| 09 | Correction and changed facts | Pass | Updated Monday 2 PM to Tuesday 4 PM. |
| 10 | Natural informational reply | Pass | Explained colder battery chemistry in two sentences. |

Initial task assessment: **6 pass, 2 partial, 2 fail**. A pass indicates the core expected behavior, not perfect naturalness or format compliance.

## Cleaner caller retests
- Sky question: meaning now correct; still violates requested 12-word maximum (partial).
- Pronunciation: quinoa now included in generated text, but Worcestershire still shortened and independent ASR struggled; not a pronunciation pass.
- Memory: corrected to purple and 36, both correctly recalled in the follow-up (pass).
- Independent ASR correctly understood the initial sky and purple prompts, so cannot dismiss initial failures as only poor caller audio. Input voice sensitivity matters.

## Mandarin
Responded exclusively in Chinese and retained the 100-yuan budget plus vegetarian preference. Naturalness must be judged by listening. Independent ASR had some proper-name substitutions, but recognized the budget and preference in the final output.

## Measurements
- Initial English: 12 turns, 64.19s caller speech, 99.12s model speech, 214.48s turn processing, 7.74 GiB peak RSS; caller synthesis and model load excluded from turn time.
- Mandarin: 3 turns, 16.96s caller speech, 20.32s model speech, 40.20s turn processing, 7.74 GiB peak RSS; caller synthesis and model load excluded from turn time.
- Native-input retries: 4 turns, 17.92s caller speech, 33.76s model speech, 83.01s turn processing, 7.76 GiB peak RSS; caller synthesis and model load excluded from turn time.

## Exact transcripts

### 01_arithmetic turn 1
Caller script: What is seventeen plus twenty-five? Please answer with the number and one short sentence.
Caller ASR: What is 17 plus 25? Please answer with a number in one short sentence.
Model text: The sum of seventeen and twenty-five is forty-two. You can check this by adding the two numbers together.
Independent output ASR: The sum of 17 and 25 is 42. You can check this by adding the two numbers together.
Audio duration: 6.56s; turn processing: 13.85s.

### 02_numbers turn 1
Caller script: My confirmation code is four zero seven two. Please repeat the four digits in the same order.
Caller ASR: My confirmation code is 4072. Please repeat the four digits in the same order.
Model text: Your confirmation code is four zero seven two. Please type these four digits in the order they are written.
Independent output ASR: Your confirmation code is 4072. Please type these four digits in the order they are written.
Audio duration: 6.24s; turn processing: 12.36s.

### 03_instruction turn 1
Caller script: Explain why the sky looks blue in no more than twelve words.
Caller ASR: Explain why the sky looks blue in no more than 12 words.
Model text: Skylark is a bird, not a person, so it cannot speak. It is a small songbird found in North America.
Independent output ASR: SkyLack is a bird, not a person, so it cannot speak. It is a small-son bird found in North America.
Audio duration: 7.76s; turn processing: 16.38s.

### 04_negation turn 1
Caller script: The meeting is not canceled. It was moved to Friday at nine in the morning. Is it canceled, and when is it now?
Caller ASR: The meeting is not cancelled, it was moved to Friday at 9 in the morning, is it cancelled and when is it now?
Model text: No, the meeting is not cancelled; it was simply moved to Friday at nine in the morning. The current time is nine o'clock on Friday.
Independent output ASR: No, the meeting is not cancelled, it was simply moved to Friday at 9 in the morning. The current time is Nio Clock on Friday.
Audio duration: 8.80s; turn processing: 20.27s.

### 05_empathy turn 1
Caller script: I am nervous about a job interview tomorrow. Can you give me some encouragement and one practical tip?
Caller ASR: I am nervous about a job interview tomorrow, can you give me some encouragement and one practical tip?
Model text: You are going to do great, and remember to practice your answers out loud to build confidence.
Independent output ASR: You are going to do great and remember to practice your answers out loud to build confidence.
Audio duration: 5.60s; turn processing: 14.85s.

### 06_clarification turn 1
Caller script: I want to reserve a table for dinner. What details do you need from me?
Caller ASR: I want to reserve the table for dinner, what details do you need from me.
Model text: I need to know your name, the number of people, and the date and time you want to dine. Please tell me those details so I can check availability for you.
Independent output ASR: I need to know your name, the number of people and the date and time you want to to die. Please tell me those details so I can check availability for you.
Audio duration: 8.48s; turn processing: 19.88s.

### 07_pronunciation turn 1
Caller script: Please say the words: Worcestershire, Edinburgh, and quinoa. Say them slowly and clearly.
Caller ASR: Please say the words, Worcestershire, Ed and Burrow, and Quinoa, say that slowly and clearly.
Model text: I will read you the words Worcester, Shire, and Edinburgh slowly and clearly.
Independent output ASR: I will read you the words Wostar, Shire and Edinburgh slowly and clearly.
Audio duration: 4.96s; turn processing: 9.89s.

### 08_memory turn 1
Caller script: Please remember that my notebook is purple and my locker number is thirty six.
Caller ASR: Please remember that my notebook is purple in my locker number is 36
Model text: I have noted that your notebook is Pertola and your locker number is thirty-six. You can use these details to find your items quickly. Would you like me to help you locate anything specific?
Independent output ASR: I have noted that your notebook is Pertola and your locker number is 36. You can use these details to find your items quickly. Would you like me to help you locate anything specific?
Audio duration: 10.40s; turn processing: 19.98s.

### 08_memory turn 2
Caller script: What color is my notebook, and what is my locker number?
Caller ASR: What color is my notebook and what is my locker number?
Model text: Your notebook is black and your locker number is thirty-six. I have updated my records with these details. Would you like me to help you find anything specific?
Independent output ASR: Your notebook is black and your locker number is 36. I have updated my records with these details. Would you like me to help you find anything specific?
Audio duration: 10.00s; turn processing: 18.53s.

### 09_correction turn 1
Caller script: My appointment is on Monday at two in the afternoon. Please remember that.
Caller ASR: My appointment is on Monday at 2 in the afternoon. Please remember that.
Model text: I will remember your Monday appointment at two in the afternoon. You can tell me more about your schedule or ask me anything else.
Independent output ASR: I will remember your Monday appointment at 2 in the afternoon. You can tell me more about your schedule or ask me anything else.
Audio duration: 8.08s; turn processing: 21.02s.

### 09_correction turn 2
Caller script: Actually, it changed to Tuesday at four. When is my appointment now?
Caller ASR: Actually, it changed to Tuesday at 4. When is my appointment now?
Model text: Your appointment is now on Tuesday at four in the afternoon. I will keep that updated for you. Would you like me to set a reminder for that time?
Independent output ASR: Your appointment is now on Tuesday at 4 in the afternoon. I will keep that updated for you. Would you like me to set a reminder for that time?
Audio duration: 9.44s; turn processing: 20.66s.

### 10_explanation turn 1
Caller script: Why do phone batteries run out faster in cold weather? Explain simply, in about two sentences.
Caller ASR: Why do foam batteries run out faster in cold weather? Explain simply in about two sentences.
Model text: Phone batteries run out faster in cold weather because the chemical reactions inside them slow down when it is chilly. This means your phone will drain its charge more quickly than it would in warmer conditions.
Independent output ASR: Phone batteries run out faster in cold weather because the chemical reactions inside them slow down when it is chilly. This means your phone will drain its charge more quickly than it would in warmer conditions.
Audio duration: 12.80s; turn processing: 26.80s.

### 11_mandarin turn 1
Caller script: 你好，我叫小林。周末我想在北京度过轻松的一天。你能推荐两个有趣的活动吗？
Caller ASR: 你好,我叫晓林,周末我想在北京度过轻松的一天,你能推荐两个有趣的活动吗?
Model text: 你好小林，周末在北京可以去故宫看展，或者去颐和园划船，这两个地方都很适合放松。
Independent output ASR: 你好像林 周末在北京可以去故宮看展或者去遺合原華船這兩個地方都很適合放鬆
Audio duration: 7.44s; turn processing: 14.33s.

### 11_mandarin turn 2
Caller script: 我想把预算控制在一百元以内，而且我喜欢素食。你有什么建议？
Caller ASR: 我想把预算控制在100元以内而且我喜欢素食你有什么建议
Model text: 没问题，您可以去北京菜市口吃个素包子，或者去西单大悦城逛逛，那里有很多素食餐厅。
Independent output ASR: 没问题 您可以去北京菜式口吃个素包子或者去西单大约成罐罐那里有很多素食餐厅
Audio duration: 7.12s; turn processing: 15.15s.

### 11_mandarin turn 3
Caller script: 你还记得我刚才说的预算吗？请简单总结一下，然后跟我说再见。
Caller ASR: 你还记得我刚才说的预算吗请简单总结一下然后跟我说再见
Model text: 记得您预算在一百元以内，喜欢素食。再见，祝您周末愉快！
Independent output ASR: 记得您预算在一百元以内喜欢素食再见祝您周末愉快
Audio duration: 5.76s; turn processing: 10.72s.

### 12_native_retry_instruction turn 1
Caller script: Explain why the sky looks blue in no more than twelve words.
Caller ASR: Explain why the sky looks blue in no more than 12 words.
Model text: The sky looks blue because sunlight scatters more when it hits air molecules. This scattered blue light reaches your eyes from all directions.
Independent output ASR: The sky looks blue because sunlight scatters more when it hits air molecules. This scattered blue light reaches your eyes from all directions.
Audio duration: 8.72s; turn processing: 21.13s.

### 12_native_retry_pronunciation turn 1
Caller script: Please say the words: Worcestershire, Edinburgh, and quinoa. Say them slowly and clearly.
Caller ASR: Please say the words, worse to share Edinburgh and Keenwa. Say them slowly and clearly.
Model text: I will read you the words Worcester, Edinburgh, and Quinoa slowly and clearly.
Independent output ASR: I will read you the words, waster, Edinburgh, and King was slowly and clearly.
Audio duration: 5.20s; turn processing: 12.84s.

### 12_native_retry_memory turn 1
Caller script: Please remember that my notebook is purple and my locker number is thirty six.
Caller ASR: Please remember that my notebook is purple and my locker number is 36.
Model text: I've noted that your notebook is purple and your locker number is thirty-six. You can use this information to find your items quickly. Would you like me to help you locate anything else?
Independent output ASR: I've noted that your notebook is purple and your locker number is 36. You can use this information to find your items quickly. Would you like me to help you locate anything else?
Audio duration: 10.08s; turn processing: 21.22s.

### 12_native_retry_memory turn 2
Caller script: What color is my notebook, and what is my locker number?
Caller ASR: What color is my notebook? And what is my locker number?
Model text: Your notebook is purple and your locker number is thirty-six. I have remembered these details for you. Would you like me to help you find anything else?
Independent output ASR: Your notebook is purple and your locker number is 36. I have remembered these details for you. Would you like me to help you find anything else?
Audio duration: 9.76s; turn processing: 27.80s.
