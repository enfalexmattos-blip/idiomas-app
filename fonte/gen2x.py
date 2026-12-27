import json,random,copy
exec(open('open.py').read()); exec(open('mi2.py').read())
gr=json.load(open('/home/claude/w/gr.json')); L=json.load(open('/home/claude/w/lessons.json')); rec=json.load(open('rec.json'))
N={k:rec[k+'|A1|1']['lang'] for k in O}
def blk(h,t,ex=()): return {'type':'cultura','h':h,'text':t,'examples':list(ex)}
ex_=lambda xs:[{'t':a,'tr':b,'ipa':'','pt':p} for a,b,p in xs]
def exercises(I,seed):
    R=random.Random(seed); pick=R.sample(I,len(I)); ex=[]
    def mc(skill,it,d):
        o=R.sample([q[2] for q in I if q[2]!=it[2]],3)+[it[2]]; R.shuffle(o)
        e={'skill':skill,'d':d,'type':'mc','options':o,'answer':o.index(it[2]),'explain':f'{it[0]} ({it[1]}) = {it[2]}'}
        if skill=='leitura': e.update(q='Leia e escolha o que é.',passage=it[0])
        else: e.update(q='Ouça e escolha o que você ouviu.',say=it[0])
        return e
    ex+=[mc('leitura',pick[n],n//2+1) for n in range(6)]+[mc('audicao',pick[-1-n],n//2+1) for n in range(6)]
    ex+=[{'skill':'escrita','d':n//2+1,'type':'text','q':f'Copie o item que se lê “{it[1]}” e é “{it[2]}”.','answer':it[0],'accept':[it[0]],'explain':f'{it[0]} = {it[2]}'} for n,it in enumerate(pick[3:9])]
    ex+=[{'skill':'fala','d':n//2+1,'type':'speak','q':f'Diga em voz alta: {it[0]}','say':it[0],'explain':'Leitura aproximada: '+it[1]} for n,it in enumerate(pick[:6])]
    return ex
OPEN=('Boas-vindas','Sobre a língua','Sobre o tema desta aula')
def front(c,theme):
    t,hi,tr,pt,lang,_,_=O[c]
    b=[blk('Boas-vindas',f'Olá! Eu sou {t}, da equipe da Série Idiomas do Mundo, e vou acompanhar você no curso de {N[c].lower()}. Seja bem-vindo(a)! Vamos devagar, ouvindo, repetindo e praticando cada passo.',ex_([(hi,tr,pt)])),blk('Sobre a língua',lang)] if theme is None else []
    return b
for c,v in O.items():
    I,b=M2[c]
    assert len({i[2] for i in I})==len(I) and len({i[0] for i in I})==len(I) and all(len(i)==3 for i in I) and len(I)>=10,c
    for lv,theme in (('MI',v[5]),('A1',None)):
        k=f'{c}|{lv}|1'; th=L[k]['th']; th['blocks']=[x for x in th['blocks'] if x['h'] not in OPEN]
        th['blocks']=front(c,None)+([blk('Sobre o tema desta aula',theme)] if theme else [])+th['blocks']; th['rev']=2
    title=gr[c]['mi'][1]
    types=['regra','regra','pegadinha','cultura']
    th={'title':title,'rev':2,'objectives':['Reconhecer, ler e repetir: '+title],
        'blocks':[blk('Sobre o tema desta aula',v[6])]+[{'type':types[n],'h':h,'text':t,'examples':ex_(I[n*3:n*3+3])} for n,(h,t) in enumerate(b)],
        'vocab':ex_(I),'didyouknow':[b[3][1]]}
    L[c+'|MI|2']={'th':th,'ex':exercises(I,c+'2')}
    r=dict(rec[c+'|MI|1']); r.update(n=2,date='26/12/2026',vocab=[i[0] for i in I]); rec[c+'|MI|2']=r
json.dump(L,open('/home/claude/w/lessons.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(rec,open('rec.json','w'),ensure_ascii=False)
print(len(L),len(rec),sum(len(v['ex'])==24 for v in L.values()))
