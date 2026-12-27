import json,random,openpyxl
exec(open('/home/claude/l1/open.py').read())
M={}
def L(c,*ls): M.setdefault(c,[]).extend(([x.split('|') for x in i.split(';')],t,b) for i,t,b in ls)
for f in 'abc':
    src=open('/home/claude/l1/mi345%s.py'%f).read().replace("M={}\ndef L(c,*ls): M[c]=[([x.split('|') for x in i.split(';')],t,b) for i,t,b in ls]","")
    exec(src)
g2=open('/home/claude/l1/gen2x.py').read(); exec(g2[g2.find('def blk'):g2.find('OPEN=')])
gr=json.load(open('/home/claude/w/gr.json')); P='/home/claude/w/lessons.json'; Ls=json.load(open(P)); rec=json.load(open('/home/claude/l1/rec.json'))
assert len(M)==18
for c,ls in M.items():
    assert len(ls)==3
    for n,(I,theme,b) in zip((3,4,5),ls):
        assert len(I)==12 and len({i[0] for i in I})==12 and len({i[2] for i in I})==12,(c,n)
        title=gr[c]['mi'][n-1]; types=['regra','regra','pegadinha','cultura']
        th={'title':title,'rev':1,'objectives':['Reconhecer, ler e repetir: '+title],
            'blocks':[blk('Sobre o tema desta aula',theme)]+[{'type':types[k],'h':h,'text':t,'examples':ex_(I[k*3:k*3+3])} for k,(h,t) in enumerate(b)],
            'vocab':ex_(I),'didyouknow':[b[3][1]]}
        Ls[f'{c}|MI|{n}']={'th':th,'ex':exercises(I,f'{c}{n}')}
        r=dict(rec[c+'|MI|1']); r.update(n=n,date='26/12/2026',vocab=[i[0] for i in I]); rec[f'{c}|MI|{n}']=r
json.dump(Ls,open(P,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(rec,open('/home/claude/l1/rec.json','w'),ensure_ascii=False)
print(len(Ls),sum(len(v['ex'])==24 for v in Ls.values()))
