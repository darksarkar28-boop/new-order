import argparse,hashlib,json
from pathlib import Path
import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--model',required=True);p.add_argument('--voices',required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
K=Kokoro(a.model,a.voices)
questions=['Hi, I found your bookshop online. Do you have a minute to help me find a new book?', 'I like light mysteries, but nothing too frightening. What kind of story should I look for?', 'Would a short novel be a good place to start?', 'I usually read on the train, so I need something easy to carry.', 'Could you tell me how to choose a book from the first page?', 'How about a book I could share with my sister?', 'She likes funny characters and a happy ending.', 'What should we talk about after reading it?', 'I want to join a book club but I am a little shy.', 'What happens at a typical book club meeting?', 'Do you need to finish the book before going?', 'I have just fifteen minutes every evening. How would you build a reading habit?', 'Should I make notes or just enjoy the story?', 'What is a good way to discover new authors?', 'I have a few old books at home. Is donating them a good idea?', 'How should I look after paperback books?', 'Could you recommend a small gift for someone who enjoys reading?', 'Would a bookmark or a notebook be useful?', 'What would you put in a cozy reading corner?', 'Thanks, Alex. Can you remind me of the two most useful things we discussed?']
def gen(text,voice,path):
 y,sr=K.create(text,voice=voice,speed=1.0,lang='en-us')
 assert sr==24000 and len(y)>sr and np.isfinite(y).all()
 sf.write(path,y,sr,subtype='PCM_16')
 return {'file':path.name,'text':text,'voice':voice,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'seconds':len(y)/sr}
man=[gen(q,'af_heart',a.out/f'caller_{i:02d}.wav') for i,q in enumerate(questions,1)]
man.append(gen('Hi, I am Alex. I really enjoy helping people find books they will love. Take your time, and tell me what you enjoy reading. We can figure it out together.','am_michael',a.out/'male_reference.wav'))
(a.out/'fixture_manifest.json').write_text(json.dumps(man,indent=2))
