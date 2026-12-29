import json,hashlib,pathlib
import numpy as np,soundfile as sf
from misaki import zh
from kokoro_onnx import Kokoro
p=pathlib.Path(__file__).resolve().parent
pairs=[
("环境对每一个人都很重要。干净的空气、清洁的水和肥沃的土壤让人们能够健康地生活。森林和河流也为许多动物提供食物和住所。如果我们保护这些自然资源，下一代就能拥有更安全、更健康的生活。","The environment is important to everyone. Clean air, clean water and fertile soil allow people to live healthy lives. Forests and rivers also provide food and shelter for many animals. If we protect these natural resources, the next generation can have a safer, healthier life."),
("近几十年来，人类大量燃烧煤炭、石油和天然气，释放了许多二氧化碳。这些气体使地球变暖。气候变化可能带来更频繁的热浪、严重的洪水和海平面上升。我们应该节约能源，并尽可能使用公共交通。","In recent decades, people have burned large amounts of coal, oil and natural gas, releasing much carbon dioxide. These gases warm the Earth. Climate change can bring more frequent heat waves, severe floods and rising sea levels. We should save energy and use public transport whenever possible."),
("塑料垃圾进入海洋后，很容易伤害海龟、海鸟和鱼类。它还可能变成越来越小的颗粒，进入食物链。请大家尽量使用可重复使用的水瓶和购物袋，不要把垃圾扔进河里，并参加社区的海滩清洁活动。","Plastic waste entering the ocean can easily harm sea turtles, seabirds and fish. It may also break into smaller particles and enter the food chain. Please use reusable water bottles and shopping bags whenever possible, never throw rubbish into rivers, and take part in community beach cleanups."),
("生物多样性意味着一个地区拥有许多不同的植物、动物和微生物。蜜蜂帮助花朵授粉，树木为鸟儿提供住所，土壤中的生物则帮助分解落叶。我们可以种植本地植物，减少农药使用，并保护野生动物的栖息地。","Biodiversity means an area has many different plants, animals and microorganisms. Bees help pollinate flowers, trees provide shelter for birds, and organisms in the soil help break down fallen leaves. We can plant native species, reduce pesticide use and protect wildlife habitats."),
("在学校，我们可以通过小小的改变来节约水和电。离开教室时关灯，洗手后关紧水龙头，并及时报告漏水的地方。假设一个水龙头每分钟浪费两升水，那么十分钟就会浪费二十升水。请大家记住这个简单的例子。","At school, we can save water and electricity through small changes. Switch off lights when leaving a classroom, close taps tightly after washing your hands, and report leaks promptly. If a tap wastes two litres of water per minute, it will waste twenty litres in ten minutes. Please remember this simple example."),
("请从今天开始选择三个实际行动。第一，走路或者骑自行车去附近的地方。第二，减少一次性塑料用品的使用。第三，不要浪费食物。每周记录自己的进展，并和同学分享经验。如果大家一起努力，就能为保护地球作出贡献。","Choose three practical actions starting today. First, walk or cycle to nearby places. Second, reduce the use of single-use plastic products. Third, do not waste food. Record your progress every week and share your experiences with classmates. If everyone works together, we can contribute to protecting the Earth.")
]
g2p=zh.ZHG2P(version="1.1")
kokoro=Kokoro(str(p/'assets/kokoro-v1.1-zh.onnx'),str(p/'assets/voices-v1.1-zh.bin'))
manifest=[]
for i,(text,reference) in enumerate(pairs,1):
    ph,_=g2p(text)
    y,sr=kokoro.create(ph,voice="zf_001",speed=1.0,is_phonemes=True)
    y=np.asarray(y,dtype=np.float32)
    assert sr==24000 and np.isfinite(y).all() and .001<np.max(np.abs(y)) and 3<len(y)/sr<30,(i,len(y)/sr)
    file=p/f"mandarin_{i:02}.wav"
    sf.write(file,y,sr,subtype='PCM_16')
    manifest.append({"turn":i,"filename":file.name,"source_mandarin":text,"reference_english":reference,"voice":"Kokoro v1.1 zh zf_001","sample_rate":sr,"seconds":len(y)/sr,"sha256":hashlib.sha256(file.read_bytes()).hexdigest()})
    print(i,len(y)/sr,flush=True)
(p/'mandarin_manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False))
print("Source duration",sum(r['seconds'] for r in manifest),flush=True)
