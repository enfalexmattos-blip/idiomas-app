import json
def walk(o,f):
    if isinstance(o,dict): f(o); [walk(v,f) for v in o.values()]
    elif isinstance(o,list): [walk(v,f) for v in o]
ES=[('a','a','ˈa'),('b','be','be'),('c','ce','θe/se'),('d','de','de'),('e','e','e'),('f','efe','ˈefe'),('g','ge','xe'),('h','hache','ˈatʃe'),('i','i','i'),('j','jota','ˈxota'),('k','ka','ka'),('l','ele','ˈele'),('m','eme','ˈeme'),('n','ene','ˈene'),('ñ','eñe','ˈeɲe'),('o','o','o'),('p','pe','pe'),('q','cu','ku'),('r','erre','ˈere'),('s','ese','ˈese'),('t','te','te'),('u','u','u'),('v','uve','ˈuβe'),('w','uve doble','ˈuβe ˈðoβle'),('x','equis','ˈekis'),('y','ye','ʝe'),('z','zeta','ˈθeta/ˈseta')]
FR=[('A','a','a'),('B','bé','be'),('C','cé','se'),('D','dé','de'),('E','e','ø'),('F','effe','ɛf'),('G','gé','ʒe'),('H','ache','aʃ'),('I','i','i'),('J','ji','ʒi'),('K','ka','ka'),('L','elle','ɛl'),('M','emme','ɛm'),('N','enne','ɛn'),('O','o','o'),('P','pé','pe'),('Q','ku','ky'),('R','erre','ɛʁ'),('S','esse','ɛs'),('T','té','te'),('U','u','y'),('V','vé','ve'),('W','double vé','dubləve'),('X','ixe','iks'),('Y','i grec','iɡʁɛk'),('Z','zède','zɛd')]
def table(t,title,text):
    return {"type":"regra","h":title,"text":text,"examples":[{"t":a.upper()+' — '+n,"tr":"","ipa":'['+i+']',"pt":"nome da letra "+a.upper()} for a,n,i in t]}
def fix(k,d):
    if k=='th2_crioulo-haitiano_MI_Adulto_1':
        def f(o):
            if o.get('t')=='jarèt': o.update(t='jou',ipa='[ʒu]',pt='dia (palavra para treinar j e ou)')
        walk(d,f)
    if k=='ex2_ingles_MI_Adulto_1':
        x=d if isinstance(d,list) else d.get('items') or list(d.values())[0]
        for i,say,opts,ans in ((0,'B',['A','B','C','D'],1),(1,'H',['A','H','K','J'],1)):
            x[i].pop('passage',None); x[i].update(skill='audicao',q='Ouça o nome da letra e escolha qual é.',say=say,options=opts,answer=ans)
        for i in (10,11): assert 'Ouça' in x[i]['q']; x[i]['q']=x[i]['q'].replace('Ouça a soletração','Leia a soletração')
    if k.endswith('espanhol_MI_Adulto_1'):
        def f(o):
            if o.get('type')=='falso' and 'll' in o.get('h',''):
                o['h']="Falso amigo: 'll' e 'y'"; o['text']="O 'll' não soa como dois 'l'. Na maior parte do mundo hispânico soa como o 'y' de 'yo'; em partes dos Andes e da Espanha mantém um som parecido com o 'lh' do português [ʎ]. A letra y sozinha é a conjunção 'e' e se pronuncia 'i'. O nome da letra é 'ye' (ou 'i griega')."
            for key in ('explain','text'):
                s=o.get(key)
                if not isinstance(s,str): continue
                s=s.replace("que não soa como 'lh' nem como dois 'l'","que não soa como dois 'l' (na maioria das regiões soa como 'i' consonantal)")
                s=s.replace("O ll não é pronunciado como dois 'l' nem como 'lh'; em muitas regiões soa como um 'i' consonantal.","O ll não soa como dois 'l'; na maioria das regiões soa como um 'i' consonantal e, em algumas, como 'lh'.")
                s=s.replace("O 'e' final de sílaba permanece firme: 'pe', não 'pi'.","O 'e' e o 'o' permanecem firmes: 'pe-rro', sem virar 'pi-rru'.")
                o[key]=s
        walk(d,f)
        if k.startswith('th2_'):
            s=d['blocks']; s.insert(1,table(ES,'As 27 letras e seus nomes','Tabela completa do abecedário espanhol.'))
    if k.endswith('frances_MI_Adulto_1'):
        def f(o):
            if o.get('t')=='ç': o.update(t='ç (c cédille)',ipa='[se sedij]' if str(o.get('ipa','')).startswith('[') else 'se sedij',pt='cê cedilha')
        walk(d,f)
        if k.startswith('th2_'): d['blocks'].insert(1,table(FR,'As 26 letras e seus nomes','Tabela completa do alfabeto francês.'))
def pretty(t): return t
