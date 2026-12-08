# usage: python3 -I tr2csv.py <toolresult.json> <alias> <out.csv>
import json,sys,csv
src,alias,out=sys.argv[1],sys.argv[2],sys.argv[3]
j=json.load(open(src))
if isinstance(j,list): j=json.loads(j[0]['text'])
d=j['data']
dom=d['shop']['myshopifyDomain']
assert dom=='ratia-fi.myshopify.com', dom
q=d[alias]
assert not q['parseErrors'], q['parseErrors']
rows=q['tableData']['rows']
keys=list(rows[0].keys()) if rows else []
w=csv.writer(open(out,'w'),delimiter=';')
w.writerow(keys)
for r in rows: w.writerow([r[k] for k in keys])
print(dom,'rows',len(rows),'cols',keys)
