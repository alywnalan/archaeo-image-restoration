import os
import requests

ROOT = os.path.dirname(__file__)
SAMPLE_DIR = os.path.join(ROOT, 'sample_images')

files_to_test = ['hebrew_sample.png', 'latin_sample.png', 'mixed_sample.png']
url = 'http://127.0.0.1:8000/api/process'

for fname in files_to_test:
    path = os.path.join(SAMPLE_DIR, fname)
    if not os.path.exists(path):
        print('Missing sample:', path)
        continue
    print('\nPosting', fname)
    with open(path, 'rb') as f:
        files = {'file': (fname, f)}
        data = {'script_hint': '', 'target_language': 'en'}
        try:
            r = requests.post(url, files=files, data=data, timeout=120)
            print('Status', r.status_code)
            try:
                js = r.json()
                print('Summary: status=%s, ocr_text_len=%d, translation=%s' % (
                    js.get('status'), len(js.get('ocr_text','')), js.get('translation',{}) if isinstance(js.get('translation',{}), dict) else js.get('translation')
                ))
            except Exception:
                print(r.text[:1000])
        except Exception as e:
            print('Request failed:', e)

print('\nDone')
