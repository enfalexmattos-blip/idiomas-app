import json,re,openpyxl,shutil,os
from openpyxl.styles import Font,PatternFill,Alignment
C=json.load(open('/home/claude/c/cancoes.json'))['trad']
# por idioma: (MI1, MI2, A1-1) = (índice da canção, por que, atividade 1, atividade 2)
D={
'en':[(0,'A melodia é a mesma usada na canção do alfabeto em inglês.','Cante as letras A a M nessa melodia.','Soletre em voz alta HIGH e LIKE, que só usam letras de A a M.'),
 (2,'Tem palavras curtas para soletrar com letras da segunda metade do alfabeto.','Soletre NOW, que só usa letras de N a Z.','Na primeira estrofe, ache as letras S, T e W e diga o nome de cada uma.'),
 (1,'Usa o verbo to be: "Life is but a dream".','Ache a forma "is" e diga a que pessoa ela se refere.','Troque o sujeito: I am, you are, he is.')],
'es':[(2,'Repetição simples, boa para os nomes das letras e as sílabas.','Soletre em espanhol a palavra PATA.','Separe em sílabas: cu-ca-ra-cha.'),
 (1,'Tem palavras boas para soletrar, inclusive com H, que não se pronuncia.','Soletre HAMBRE e diga o nome do H (hache).','Cante o primeiro verso e marque o som do LL em "pollitos".'),
 (0,'A ligação é parcial: a canção não usa o verbo ser, mas usa "de", para origem.','Ache "De la Sierra Morena" e monte a frase "Soy de ..." com a sua cidade.','Ache as palavras "negros" e "lindo" e use-as com "Es ...".')],
'fr':[(2,'O refrão repete um nome ótimo para soletrar.','Soletre ALOUETTE com os nomes franceses das letras.','Ache as letras E, J e G e compare os nomes com os do português.'),
 (0,'"Frère" traz o acento grave.','Soletre FRÈRE dizendo "accent grave".','Soletre JACQUES, atento aos nomes do J e do Q.'),
 (1,'Usa o verbo être: "Ma chandelle est morte".','Ache a forma "est" e diga o sujeito dela.','Troque o sujeito: je suis, tu es, il est.')],
'it':[(1,'Curta e repetitiva, só com letras do alfabeto italiano de 21 letras.','Soletre MONDO e TERRA.','Marque as consoantes duplas em "terra" e "tutti".'),
 (0,'J, K, W, X e Y não aparecem nesta letra, como é comum em palavras italianas.','Procure J, K, W, X e Y na letra e confirme que nenhuma aparece.','Soletre CAMPANARO.'),
 (2,'Usa o verbo essere: "placida è l\'onda".','Ache as duas vezes em que aparece "è".','Troque o sujeito: io sono, tu sei, lei è.')],
'de':[(1,'Tem nome próprio e palavras para soletrar.','Soletre WELT e HUT em alemão.','Ache um "ä" e diga o nome dele.'),
 (0,'Está cheia de vogais com trema.','Ache Köpfchen, Schwänzchen e Höh e marque o trema.','Soletre SEE e WASSER.'),
 (2,'Tem pronome e presente: "Du grünst".','Ache "du" e a terminação -st do verbo.','Diga com "ich" e com "er": ich komme, er kommt.')],
'tr':[(2,'Tem muitas letras do começo do alfabeto turco.','Ache B, C e G em "boncuk" e "geldi". O C turco soa como "dj".','Soletre GELDİ.'),
 (1,'Tem o Ğ e o I sem ponto.','Ache "Yağ" e perceba que o Ğ alonga a vogal.','Ache o "ı" em "satarım" e compare com o "i" de "iyi".'),
 (0,'Usa "ben" (eu), vocabulário desta aula. A cópula em sufixo quase não aparece.','Ache "ben" no último verso.','Crie duas frases suas: "Ben öğrenciyim", "Ben hemşireyim".')],
'pl':[(2,'Tem várias letras do começo do alfabeto polonês.','Ache B, C, D e E na primeira estrofe.','Soletre DO.'),
 (0,'Tem o Ł, que soa como o "u" de "mau".','Ache Ł em "Wlazł", "płotek" e "Ładna".','Ache o Ń em "Zaśpiewaj"? Não há: compare com o Ś, que aparece.'),
 (1,'A ligação é parcial: não usa o verbo być, mas é a saudação de aniversário.','Cante trocando para o nome de um amigo depois de "Sto lat".','Apresente-se em seguida: "Jestem ...".')],
'ru':[(1,'Usa bastante А, К, М e О.','Ache "Калинка" e "моя" e nomeie as letras conhecidas.','Separe em sílabas: ка-лин-ка.'),
 (0,'Tem В e Р, letras que parecem latinas, mas soam diferente.','Ache В em "Во" e Р em "берёза".','Ache С em "стояла"; soa como "s".'),
 (2,'Mostra o gênero feminino: "ёлочка" e "она".','Ache "она" (ela) e a palavra que ela substitui.','Ache o adjetivo "стройная" e note a terminação feminina -ая.')],
'uk':[(1,'"молотили" junta М, О e Т.','Ache М, О e Т em "молотили".','Separe em sílabas: мо-ло-ти-ли.'),
 (2,'Tem Н, В, Р e С.','Ache Н em "Ніч" e С em "ясная".','Ache Р em "зоряна" e pronuncie o R vibrante.'),
 (0,'Traz palavras dos dois gêneros.','Ache "ластівочка" (feminino, termina em -а).','Ache "Господаря" e diga a forma básica, "господар" (masculino).')],
'el':[(1,'Tem Β e Γ logo nos primeiros versos.','Ache Β em "Βρέχει" (som de "v").','Ache Γ em "γέρος".'),
 (0,'É uma canção sobre aprender as letras.','Ache Θ em "Θεού" e Η em "πηγαίνω".','Ache todas as vezes em que aparece Ε ou ε.'),
 (2,'A ligação é parcial: não usa o verbo είμαι.','Ache "κοπέλα" (moça) e diga "Είμαι κοπέλα" ou "Είμαι φοιτητής".','Ouça e repita o primeiro verso.')],
'ar':[(2,'Versos curtos para acompanhar a leitura da direita para a esquerda.','Acompanhe cada verso com o dedo, começando pela direita.','Ache "ريما" e identifique a primeira e a última letra.'),
 (1,'Tem muitos alifes (ا).','Ache o alif em "لما", "بدا" e "مال".','Note que "بدا" termina em alif, que alonga o "a".'),
 (0,'Traz o artigo ال várias vezes.','Ache "البدر", "الوداع" e "الشكر".','Em qual o L não se pronuncia? Em "الشكر", porque ش é letra solar.')],
'he':[(2,'Versos curtos para treinar a leitura da direita para a esquerda.','Acompanhe cada verso com o dedo, começando pela direita.','Ache "כל" e identifique as duas letras.'),
 (0,'Tem Alef e Bet.','Ache Alef em "אחים".','Ache Bet/Vet em "הבה" e "בלב".'),
 (1,'Traz o artigo ה várias vezes.','Ache "השרת", "המלכים" e "הקדוש".','Tire o artigo e leia a palavra sem ele.')],
'hi':[(2,'A barra superior do devanágari fica bem visível nas palavras curtas.','Acompanhe a barra em "जय जगदीश हरे".','Separe as letras de "जय".'),
 (1,'Repete o som "a" longo.','Ache o sinal ा em "राजा" e "राम".','Compare o "a" curto de "रघुपति" com o longo de "राम".'),
 (0,'Usa o verbo होना na forma है.','Ache "है" nos versos.','Monte a frase "मैं नर्स हूँ" e compare हूँ com है.')],
'ja':[(0,'Mistura hiragana e kanji (não há katakana).','Ache o hiragana さくら e o kanji 空 (céu).','Diga quais sinais de "弥生の空は" são hiragana.'),
 (2,'Toda em hiragana, com vogais da primeira fileira.','Ache う e お em "せかいのうちで おまえほど".','Leia em voz alta só as vogais que encontrar.'),
 (1,'Tem a partícula は, usada na frase "X は Y です".','Ache "夢は" e note que は se lê "ua".','Monte "わたしは...です" com o seu nome.')],
'ko':[(2,'Sílabas repetidas, ótimas para ver os blocos.','Separe as letras do bloco "새" (ㅅ + ㅐ).','Ache "새야" e conte quantos blocos tem.'),
 (1,'Tem as vogais ㅏ e ㅓ.','Ache ㅏ em "도라지" (라).','Ache ㅓ em "캐어도" (어).'),
 (0,'Usa "나" (eu, informal). Na aula usa-se "저" (formal).','Ache "나를" no segundo verso.','Apresente-se na forma formal: "저는 ...이에요/예요".')],
'zh':[(2,'Versos lentos para treinar a leitura do pinyin.','Antes de cantar, leia o primeiro verso falando os tons; na música a melodia os modifica.','Ache "天" (tiān) e identifique inicial e final.'),
 (0,'Tem os finais "o" e "a".','Ouça "mò" (茉) e perceba o final "o".','Ouça "huā" (花) e perceba o final "a".'),
 (1,'Frases curtas e diretas.','Ache "没有" (não ter) e diga o que falta em cada tigre.','Monte frases com a ordem sujeito, verbo, objeto: "我叫...".')],
'af':[(2,'Palavras curtas para o alfabeto.','Soletre KOM e SEE.','Ache "oo" em "rietkooi".'),
 (0,'Tem muitas vogais dobradas.','Ache "maar", "weer" e "Mooirivier".','Soletre MAAR letra por letra.'),
 (1,'Traz a saudação "Goeiemôre", da aula.','Ache "Goeiemôre" e use para cumprimentar alguém.','Ache "my vrou" e "my man" e apresente uma pessoa.')],
'ht':[(0,'Letra curtíssima, boa para "uma letra, um som".','Leia cada letra de "Dodo titit".','Ache o "ou" em "Si ou pa dodo" e pronuncie como "u".'),
 (2,'Tem vogais com acento.','Ache "Dèyè" e "bèl" (è aberto).','Ache o "ou" em "gwo touf".'),
 (1,'Usa os pronomes "ou" e "mwen", da aula.','Ache "ou prale" e "Mwen prale".','Responda: "Mwen prale ..." (eu vou para ...).')],
}
# correção: atividade sem sentido no polonês
D['pl'][1]=D['pl'][1][:3]+('Ache o Ś em "Zaśpiewaj" e pronuncie como um "sh" suave.',)
keys=['MI|1','MI|2','A1|1']
E={c:{k:{'i':d[0],'w':d[1]} for k,d in zip(keys,v)} for c,v in D.items()}
assert len(E)==18
for c,v in E.items(): assert sorted(x['i'] for x in v.values())==[0,1,2],c
_W=json.load(open('/home/claude/c/why2.json'))
for c,v in E.items():
    for n in (3,4,5): v['MI|%d'%n]={'i':n,'w':_W[c][n-3]}
json.dump(E,open('/home/claude/c/musaula.json','w'),ensure_ascii=False)
p='/home/claude/w/index.html'; s=open(p).read()
js='''/*MUSAULA*/
const MUSAULA='''+json.dumps(E,ensure_ascii=False)+''';
function musAula(n){const c=lc(),m=(MUSAULA[c]||{})[course.level+'|'+n];if(!m)return null;const s=CANCOES.trad[c][m.i],p=prog.cz||(prog.cz={p:true,t:true}),box=h('div',{});
 const draw=()=>{box.replaceChildren(...s.l.map(l=>h('p',{},h('b',{dir:'auto',style:'display:block'},l[0]),p.p?h('span',{class:'mut',style:'display:block'},l[1]):null,p.t?h('i',{style:'display:block'},l[2]):null)))};draw();
 const opt=(k,t)=>{const i=h('input',{type:'checkbox',style:'width:auto',onchange:()=>{p[k]=i.checked;save();draw()}});i.checked=p[k];return h('label',{style:'margin-right:12px'},i,' '+t)};
 return sec('🎵 Música da aula','cultura',h('p',{},h('b',{dir:'auto'},s.t)),h('p',{},m.w),h('p',{},h('a',{href:s.u,target:'_blank',rel:'noopener',style:'color:var(--b)'},s.exact?'▶ Ouvir no Spotify':'▶ Buscar no Spotify')),h('p',{},opt('p','Pronúncia aportuguesada'),opt('t','Tradução')),box,s.n?h('p',{class:'mut'},s.n):null)}
/*FIM MUSAULA*/
'''
s=re.sub(r'/\*MUSAULA\*/.*?/\*FIM MUSAULA\*/\n','',s,flags=re.S)
s=s.replace('/*FIM CANCOES*/\n','/*FIM CANCOES*/\n'+js)
if 'const mus=musAula(n)' not in s:
    a="r.append(theory,h('p',{class:'mut'},'Conteúdo gerado por IA"
    assert a in s; s=s.replace(a,"const mus=musAula(n);if(mus)theory.append(mus);\n "+a)
    b="[['🎵 ',th.music,"; assert b in s; s=s.replace(b,"[['🎵 ',musAula(n)?'':th.music,")
open(p,'w').write(s)
# aprende a função de salvar usada por letras()
assert re.search(r'\bsave\(',s[s.find('function letras'):s.find('/*FIM CANCOES*/')]), 'ver nome de save'
# planilhas
N={'en':'Inglês','es':'Espanhol','fr':'Francês','it':'Italiano','de':'Alemão','tr':'Turco','pl':'Polonês','ru':'Russo','uk':'Ucraniano','el':'Grego','ar':'Árabe','he':'Hebraico','hi':'Hindi','ja':'Japonês','ko':'Coreano','zh':'Mandarim','af':'Africâner','ht':'Crioulo haitiano'}
def sheet(path,out):
    wb=openpyxl.load_workbook(path)
    if 'Música da aula' in wb.sheetnames: del wb['Música da aula']
    ws=wb.create_sheet('Música da aula')
    ws.append(['Idioma','Nível','Aula','Música','Por que esta música','Link Spotify'])
    for c,v in E.items():
        for k in ['MI|1','MI|2','MI|3','MI|4','MI|5','A1|1']:
            m=v[k]; so=C[c][m['i']]; lv,n=k.split('|'); ws.append([N[c],lv,int(n),so['t'],m['w'],so['u']])
    for x in ws[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='1F4E78')
    for col,w in zip('ABCDEF',[18,8,6,28,60,48]): ws.column_dimensions[col].width=w
    for row in ws.iter_rows(min_row=2):
        for x in row: x.alignment=Alignment(wrap_text=True,vertical='top')
    ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions; wb.save(out)
o='/home/claude/rel/v3.8/'; os.makedirs(o,exist_ok=True); r='/home/claude/rel/v3.7/'
sheet(r+'Musicas_Idiomas_do_Mundo_v3.7.xlsx',o+'Musicas_Idiomas_do_Mundo_v3.8.xlsx')
sheet(r+'Estrutura_APK_Idiomas_do_Mundo_v3.7.xlsx',o+'Estrutura_APK_Idiomas_do_Mundo_v3.8.xlsx')
m='/home/claude/m/Matriz_Didatica_Idiomas_do_Mundo.xlsx'; sheet(m,m)
print('ok')

# todas as aulas com canção diferente dentro de cada idioma
for c,v in E.items(): assert len({x['i'] for x in v.values()})==6,c
# abas Letras e Músicas
exec(re.search(r'def aba\(wb\):.*?ws\.freeze_panes=.D2.; ws\.auto_filter\.ref=ws\.dimensions\n',open('/home/claude/c/songs.py').read(),re.S).group(0))
from openpyxl.styles import Alignment
D2=json.load(open('/home/claude/c/cancoes.json')); S=D2['trad']; A=D2['art']
for f in (o+'Musicas_Idiomas_do_Mundo_v3.8.xlsx',o+'Estrutura_APK_Idiomas_do_Mundo_v3.8.xlsx',m):
    wb=openpyxl.load_workbook(f); aba(wb)
    wb.move_sheet('Música da aula',len(wb.sheetnames)-1-wb.sheetnames.index('Música da aula')); wb.save(f)
print('abas ok')
