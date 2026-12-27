sec="1"
import re,json,csv,hashlib,collections
from pathlib import Path
pdf='input/GNU_Coding_Standards.pdf'
lines={}
sections={}
for row in Path('source.txt').read_text().split('\n'):
 if not row:continue
 loc,s=row.split('\t',1)
 p,l=map(int,loc.split('.'))
 lines[p,l]=s
 if 5<=p<=79:
  m=re.match(r'^([1-8](?:\.\d{1,2}){0,2}) [A-Z-]',s)
  if m:sec=m[1]
  sections[p,l]=sec
items=[]
for row in Path('tools/checks.txt').read_text().splitlines():
 ref,en,ja=row.split('|')
 p,a,b=map(int,re.split('[.-]',ref))
 sec=sections[p,a]
 assert a<=b and sections[p,b]==sec and en.endswith('?') and ja.endswith('か。'),row
 items.append(dict(id='',check_en=en,check_ja=ja,chapter=int(sec[0]),section=sec,pdf_page=p,line_start=a,line_end=b,result='',evidence='',source_lines=[lines[p,i] for i in range(a,b+1)]))
items.sort(key=lambda x:(x['pdf_page'],x['line_start']))
for i,x in enumerate(items,1):x['id']=f'GNU-{i:03}'
fields=list(items[0])[:-1]
with open('audit.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fields,extrasaction='ignore',quoting=csv.QUOTE_ALL)
 w.writeheader()
 w.writerows(items)
data=dict(source=pdf,sha256=hashlib.sha256(Path(pdf).read_bytes()).hexdigest(),edition=lines[1,3],numbering='Physical PDF pages from 1 including cover. Lines from 1 per page, as in source.txt (PDFKit, nonblank lines including headers). Both endpoints inclusive.',scope='Selected checks from chapters 2–8. Apply only in the stated context. Recommendations retain their original force. See source_lines.',result_options={'Yes':'適合','No':'不適合','N/A':'対象外','':'未確認'},count=len(items),items=items)
Path('audit.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
rows=list(csv.DictReader(open('audit.csv',encoding='utf-8-sig',newline='')))
out=json.loads(Path('audit.json').read_text())['items']
assert rows==[{k:str(x[k]) for k in fields} for x in out]
assert len(set(x['check_en'] for x in out))==len(out)
print(len(out),collections.Counter(x['chapter'] for x in out))
print(' '.join(dict.fromkeys(x['section'] for x in out)))
