# English Йўли: инглизча овоз файлларини (audio/*.mp3) тайёрлаш
# Ишлатиш:  pip install gTTS   ва кейин   python make_audio.py
# Интернет керак. Тахминан 1200 та қисқа файл, бир неча дақиқа олади.
import json, os, re, sys, time

try:
    from gtts import gTTS
except ImportError:
    sys.exit("Аввал ўрнатинг:  pip install gTTS")

def slug(t):  # сайтдаги sg() функцияси билан бир хил бўлиши шарт
    return re.sub(r'[^a-z0-9]+', '_', t.lower()).strip('_')[:100]

items = json.load(open('audio_list.json', encoding='utf-8'))
os.makedirs('audio', exist_ok=True)
made = skipped = failed = 0
for i, t in enumerate(items, 1):
    f = os.path.join('audio', slug(t) + '.mp3')
    if os.path.exists(f):
        skipped += 1
        continue
    for attempt in range(3):
        try:
            gTTS(t, lang='en').save(f)
            made += 1
            break
        except Exception:
            time.sleep(2)
    else:
        failed += 1
        print('Хато:', t)
    if i % 50 == 0:
        print(f'{i}/{len(items)} ...')
    time.sleep(0.3)
print(f'Тайёр: {made} та янги, {skipped} та аввалдан бор, {failed} та хато.')
print("audio/ папкасини index.html ёнига GitHub'га юкланг.")
