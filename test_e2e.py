import requests
import os
import sys

ROOT = os.path.dirname(__file__)
SAMPLE_DIR = os.path.join(ROOT, 'sample_images')

path = os.path.join(SAMPLE_DIR, 'greek_sample.png')
if not os.path.exists(path):
    # try to pick any sample file
    if os.path.isdir(SAMPLE_DIR):
        for f in os.listdir(SAMPLE_DIR):
            if f.lower().endswith(('.png', '.jpg', '.jpeg', '.tif', '.tiff', '.pdf', '.docx')):
                path = os.path.join(SAMPLE_DIR, f)
                break

if not os.path.exists(path):
    print('No sample file found in', SAMPLE_DIR)
    sys.exit(2)

print('Using sample file:', path)

url = 'http://127.0.0.1:8000/api/process'
files = {'file': open(path, 'rb')}
data = {'script_hint': 'greek', 'target_language': 'en'}

try:
    r = requests.post(url, files=files, data=data, timeout=60)
    print('HTTP', r.status_code)
    try:
        print('JSON response:')
        print(r.json())
    except Exception:
        print('Response text:')
        print(r.text)
except Exception as e:
    print('Request failed:', str(e))
    sys.exit(1)
finally:
    try:
        files['file'].close()
    except Exception:
        pass
