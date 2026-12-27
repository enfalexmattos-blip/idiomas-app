import json,openpyxl,re
from openpyxl.styles import Font,Alignment,PatternFill
src=openpyxl.load_workbook('/home/claude/m/Matriz_Didatica_Idiomas_do_Mundo.xlsx')
M=list(src['Matriz'].iter_rows(values_only=True)); H={h:i for i,h in enumerate(M[0])}
L=json.load(open('/home/claude/w/lessons.json')); A=json.load(open('alfa.json')); C=json.load(open('cultura.json')); X=json.load(open('extra.json')); META=json.load(open('metas.json'))
codes='en es fr it de tr pl ru uk el ar he hi ja ko zh af ht'.split()
# gírias | palavrões (registro adulto: reconhecer, evitar usar)
T={'en':('cool = legal;no worries = sem problema;hang out = passar o tempo juntos;gonna = going to','damn = droga;crap = porcaria;shit = merda;bloody = maldito (britânico)'),
'es':('guay = legal (Espanha);chido = legal (México);vale = ok (Espanha);che = ei (Argentina)','joder (Espanha);mierda = merda;coño (Espanha);carajo'),
'fr':('bouffer = comer;mec = cara;ouf = louco;kiffer = curtir','merde = merda;putain;zut = droga (leve);con = idiota'),
'it':('figo = legal;boh = sei lá;che figata = que massa;sbattimento = trabalheira','cavolo = droga (leve);cazzo;merda;stronzo = babaca'),
'de':('krass = incrível;geil = muito bom (informal);Alter = cara;chillen = relaxar','Mist = droga (leve);Scheiße = merda;verdammt = maldito;Arschloch = babaca'),
'tr':('kanka = parça;aynen = isso mesmo;hadi ya = sério?;kafayı yemek = pirar','kahretsin = droga;lanet olsun = maldição;bok = merda;salak = idiota'),
'pl':('spoko = tranquilo;siema = e aí;ziom = parceiro;masakra = que loucura','cholera = droga;kurczę = poxa (leve);gówno = merda;kurwa (muito forte)'),
'ru':('круто = legal;чувак = cara;блин = poxa;фигня = bobagem','чёрт = diabo/droga;дерьмо = merda;сволочь = canalha;сука (muito forte)'),
'uk':('круто = legal;чувак = cara;класно = ótimo;забий = esquece','чорт = droga;лайно = merda;падлюка = canalha;курва (muito forte)'),
'el':('ρε = ei, cara;τέλεια = perfeito;φάση = situação, rolê;άκυρο = nada a ver','γαμώτο = droga (forte);σκατά = merda;μαλάκας (muito forte);ανόητος = tolo (leve)'),
'ar':('يلا = vamos;خلاص = chega, pronto;تمام = beleza;يعني = tipo, quer dizer','تباً = maldição;اللعنة = maldição;غبي = idiota;حمار = burro (ofensivo)'),
'he':('סבבה = beleza;אחלה = ótimo;יאללה = vamos;וואלה = sério?','לעזאזל = que diabo;חרא = merda;אידיוט = idiota;זין (muito forte)'),
'hi':('यार = cara, amigo;जुगाड़ = gambiarra;बिंदास = descolado;पक्का = com certeza','धत् = droga (leve);बेवकूफ़ = idiota;कमीना = canalha;साला (ofensivo)'),
'ja':('やばい = nossa / que incrível ou que ruim;まじ = sério;めっちゃ = muito;うざい = irritante','くそ = droga/merda;ちくしょう = maldição;ばか = idiota;このやろう = seu desgraçado'),
'ko':('대박 = incrível;헐 = nossa;짱 = o melhor;꿀잼 = muito divertido','젠장 = droga;바보 = bobo (leve);미친 = louco (ofensivo);씨발 (muito forte)'),
'zh':('牛 = incrível;加油 = força!;给力 = muito bom;吃瓜 = assistir à fofoca','该死 = maldição;混蛋 = canalha;笨蛋 = idiota;他妈的 (forte)'),
'af':('lekker = muito bom;bru = cara, irmão;jol = festa, diversão;sommer = simplesmente','bliksem = droga (forte);donder = droga (forte);kak = merda;dom = burro'),
'ht':('sak pase? = e aí?;n ap boule = tudo indo;dakò = ok;anfòm = de boa','tonnè = droga (leve);mèd = merda;enbesil = imbecil;sòt = tolo'),
}
assert len(T)==18
NOMES={}
rows=M[1:]
langs=list(dict.fromkeys(r[0] for r in rows)); assert len(langs)==18 and len(rows)==7560
def cl(v): return '' if v is None else v
def j(a): return '\n'.join(a)
wb=openpyxl.Workbook(); idx=wb.active; idx.title='Índice'
head=Font(bold=True,color='FFFFFF'); fill=PatternFill('solid',fgColor='0B2049')
def style(ws,w,freeze='A2'):
    for c in ws[1]: c.font=head; c.fill=fill; c.alignment=Alignment(wrap_text=True,vertical='top')
    for i,v in enumerate(w): ws.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width=v
    ws.freeze_panes=freeze; ws.auto_filter.ref=ws.dimensions
    for r in ws.iter_rows(min_row=2):
        for c in r: c.alignment=Alignment(wrap_text=True,vertical='top')
cols=['Nível','Aula','Tema','Conteúdo gramatical / alfabetização','Diálogo','Termos (vocabulário)','Verbos','Expressões','Verbos frasais','Verbos preposicionados','Gírias','Palavrões','Expressões nativas','Cultura / curiosidades','Status']
idx.append(['Idioma','Aulas (7 níveis × 60)','Com teoria e exercícios elaborados','Com diálogo','Com termos','Meta de proficiência'])
for k,(lang,c) in enumerate(zip(langs,codes)):
    ws=wb.create_sheet(lang[:31]); ws.append(cols); el=dlg=voc=0
    for r in [r for r in rows if r[0]==lang]:
        lv=r[H['Nível']]; num=str(r[H['Nº da aula']]); n=int(num.split('-')[-1]); n=n if lv=='MI' else (n-1)%60+1
        les=L.get('%s|%s|%d'%(c,lv,n)) if (lv!='MI' or True) else None
        th=les['th'] if les else None
        dia=j('%s: %s%s — %s'%(d['who'],d['t'],' ('+d['tr']+')' if d.get('tr') else '',d['pt']) for d in th.get('dialogue',[])) if th else ''
        terms=cl(r[H['Vocabulário']])
        if th: terms=j('%s%s = %s'%(v['t'],' ('+v['tr']+')' if v.get('tr') else '',v['pt']) for v in th.get('vocab',[])) or terms
        cult=''
        if lv=='MI': f=C[c][(n-1)%12]; cult=f['h']+': '+f['t']
        if th: cult=j(([cult] if cult else [])+[b['text'] for b in th['blocks'] if b['type']=='cultura']+th.get('didyouknow',[]))
        el+=bool(th); dlg+=bool(dia); voc+=bool(terms)
        ws.append([lv,n,cl(r[H['Tema da unidade']]) or (th or {}).get('title',''),cl(r[H['Conteúdo gramatical (MI: alfabetização)']]),dia,terms,cl(r[H['Verbos']]),cl(r[H['Expressões de vocabulário']]),cl(r[H['Verbos frasais']]),cl(r[H['Verbos preposicionados']]),cl(r[H['Gírias']]),cl(r[H['Palavrões']]),cl(r[H['Expressões nativas']]),cult,'Elaborada' if th else 'A elaborar'])
    assert ws.max_row==421,(lang,ws.max_row)
    style(ws,[7,6,34,36,42,42,30,26,20,22,18,14,22,60,11],'D2')
    idx.append([lang,420,el,dlg,voc,META[c][0]])
style(idx,[18,20,30,14,12,80])
def sheet(name,cols,data,w):
    ws=wb.create_sheet(name); ws.append(cols)
    for d in data: ws.append(d)
    style(ws,w)
nm=dict(zip(codes,langs))
sheet('Gírias e palavrões',['Idioma','Tipo','Expressão e sentido','Nível sugerido','Uso'],[[nm[c],t,x,'B2 em diante' if t=='Gíria' else 'C1 em diante (adulto)','Informal' if t=='Gíria' else 'Vulgar: reconhecer, evitar usar'] for c,(g,p) in T.items() for t,s in (('Gíria',g),('Palavrão',p)) for x in s.split(';')],[18,12,44,22,34])
sheet('Alfabetizador',['Idioma','Lição','Letra ou som','Nome','Som para brasileiro','Palavra','Leitura','Sentido'],[[nm[c],i//5+1,*x] for c,l in A.items() for i,x in enumerate(l)],[18,7,14,20,36,18,18,20])
for n in ('Cultura MI','Saúde pós-C2','Músicas'):
    s=src[n]; data=[list(r) for r in s.iter_rows(values_only=True)]
    sheet(n,data[0],data[1:],[s.column_dimensions[openpyxl.utils.get_column_letter(i+1)].width for i in range(len(data[0]))])
wb.save('/home/claude/rel/v3.2/Estrutura_APK_Idiomas_do_Mundo.xlsx')
for r in idx.iter_rows(min_row=2,max_row=4,values_only=True): print(r[:5])
