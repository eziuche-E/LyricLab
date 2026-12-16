from pathlib import Path
import json,csv,hashlib
data=list(json.loads(Path('catalog.json').read_text()).values())
total=0
for d in data:
 i=d['id']
 assert hashlib.sha256((Path('source')/d['file']).read_bytes()).hexdigest() == list(json.loads(Path('catalog.json').read_text()))[int(i)-1]
 rows=list(csv.DictReader(open('frames/'+i+'.csv')))
 assert len(rows)==d['frames']
 for j,row in enumerate(rows):
  assert j==int(row['frame']) and abs(float(row['seconds'])-j/30)<.00001
 for j in range((len(rows)+99)//100):assert Path(f'local/{i}-{j:03}.jpg').is_file()
 total+=len(rows)
print(len(data),total,total/30)
Path('review.html').write_text(Path('viewer.template').read_text(encoding='utf8').replace('CATALOG',json.dumps(data)),encoding='utf8')

