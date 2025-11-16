import os
import sys
from PIL import Image
import zipfile
import requests
import io

ROOT = os.path.dirname(__file__)
SAMPLE_DIR = os.path.join(ROOT, 'sample_images')

png = os.path.join(SAMPLE_DIR, 'greek_sample.png')
if not os.path.exists(png):
    print('Source image not found:', png)
    sys.exit(2)

pdf_path = os.path.join(SAMPLE_DIR, 'greek_sample.pdf')
print('Creating PDF:', pdf_path)
img = Image.open(png).convert('RGB')
img.save(pdf_path, 'PDF')

# Create minimal docx
docx_path = os.path.join(SAMPLE_DIR, 'greek_sample.docx')
print('Creating DOCX:', docx_path)
content_types = '''<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''
rels = '''<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="/word/document.xml"/>
</Relationships>'''
document = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p>
      <w:r>
        <w:t>αρχαιος κοσμος</w:t>
      </w:r>
    </w:p>
  </w:body>
</w:document>'''

with zipfile.ZipFile(docx_path, 'w') as z:
    z.writestr('[Content_Types].xml', content_types)
    z.writestr('_rels/.rels', rels)
    z.writestr('word/document.xml', document)

# Now post both files
url = 'http://127.0.0.1:8000/api/process'
for p in [pdf_path, docx_path]:
    print('\nPosting', p)
    with open(p, 'rb') as f:
        files = {'file': (os.path.basename(p), f)}
        data = {'script_hint': 'greek', 'target_language': 'en'}
        try:
            r = requests.post(url, files=files, data=data, timeout=120)
            print('Status', r.status_code)
            try:
                print(r.json())
            except Exception:
                print(r.text)
        except Exception as e:
            print('Request failed:', e)

print('\nDone')
