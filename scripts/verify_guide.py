"""Check published documentation copies, hashes and local navigation without network."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs'
class Links(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.links=[];self.tables=0
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.add(d['id'])
  if tag=='a':self.links.append(d.get('href',''))
  if tag=='table':self.tables+=1
manifest=json.loads((OUT/'manifest.json').read_text('utf8'))
for name,digest in manifest.items():
 data=(ROOT/name).read_bytes()
 assert hashlib.sha256(data).hexdigest()==digest,name
 assert (OUT/Path(name).name).read_bytes()==data,name
p=Links();page=(OUT/'index.html').read_text('utf8');p.feed(page)
for href in p.links:
 if href.startswith('#'):assert href[1:] in p.ids,href
 elif not href.startswith('https://'):assert (OUT/href).is_file(),href
assert p.tables>0,'Schema table missing'
assert '\ufffd' not in page
book=json.loads((ROOT/'assets/example-book.json').read_text('utf8'))
assert book['title']=='예제 작품' and book['prefix']=='MYBOOK'
assert book['chapters'][0]['title']=='예제 장'
print(json.dumps(dict(status='PASS',source_documents=len(manifest),links=len(p.links),tables=p.tables,example_metadata_generic=True,actual_audio_tested=False)))
