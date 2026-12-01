from bs4 import BeautifulSoup
import json,sys
s=BeautifulSoup(open(sys.argv[1]).read(),'html.parser')
out=[]
for h in s.find_all('h3'):
    t=h.get_text(' ',strip=True)
    if not (t.startswith('롱폼 #') or t.startswith('쇼츠 #')): continue
    ep={'title':t,'meta':[],'rows':[]}
    for sib in h.find_next_siblings():
        if sib.name in ('h2','h3'): break
        tables=[sib] if sib.name=='table' else sib.find_all('table')
        if tables:
            for tb in tables:
                for tr in tb.find_all('tr'):
                    cells=[c.get_text(' ',strip=True) for c in tr.find_all(['td','th'])]
                    ep['rows'].append(cells)
        else:
            ep['meta'].append(sib.get_text(' ',strip=True))
    out.append(ep)
json.dump(out,open('eps.json','w'),ensure_ascii=False,indent=1)
