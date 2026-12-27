import json,re
exec(open('cult.py').read()); exec(open('/home/claude/l1/rich.py').read().split('EIXOS=')[0])
C={}
for c,v in D.items():
    hi,ca,so,si,_,gr,_=R[c]; p=P[c].split('|'); v=[x.split('|') for x in v]; assert len(v)==7 and len(p)==5
    f=lambda h,t,i:{'h':h,'t':t,'i':i}
    paises,infl,com,festa,mus,lit,lug=v
    C[c]=[f('História',hi,p[0]),f('Países onde é falado',*paises),f('Influência no mundo',*infl),f('Características',ca,p[1]),f('Sons',so,p[2]),f('Sílabas',si,p[3]),f('Grafia',gr,p[4]),f('Culinária',*com),f('Festas',*festa),f('Música',*mus),f('Literatura',*lit),f('Lugares',*lug)]
assert len(C)==18
E={}
for k,w in {'👋':'olá|oi|oi / olá|olá / oi|adeus|tchau|até logo','🌅':'bom dia|manhã','🌇':'boa tarde|tarde','🌙':'boa noite|noite|lua','🙏':'obrigado|obrigada|por favor','👩':'mãe|mamãe|mulher','👨':'pai|papai|homem','👶':'bebê','👦':'menino|filho','👧':'menina|filha','👵':'avó|vovó','👴':'avô|vovô','🧑‍🤝‍🧑':'amigo|amiga|amigos','👨‍👩‍👧':'família','🏠':'casa|lar|em casa','🏫':'escola','📖':'livro|ler','✏️':'lápis|escrever|caneta','🧑‍🏫':'professor|professora','🧑‍🎓':'aluno|aluna|estudante','🧑‍⚕️':'médico|médica|enfermeiro|enfermeira','🏥':'hospital','💊':'remédio|farmácia','💧':'água','🍞':'pão','🥛':'leite','☕':'café','🍵':'chá','🍎':'maçã','🍌':'banana','🍊':'laranja','🍇':'uva','🍚':'arroz','🐟':'peixe','🍖':'carne','🧀':'queijo','🥚':'ovo','🍲':'sopa','🍰':'bolo','🧂':'sal','🍷':'vinho','🍺':'cerveja','🍽️':'comida|mesa posta|jantar|almoço','🍣':'sushi','🐱':'gato','🐶':'cachorro|cão','🐦':'pássaro|ave','🐴':'cavalo','🐄':'vaca','🌳':'árvore','🌸':'flor','☀️':'sol','⭐':'estrela','🌧️':'chuva','❄️':'neve','🔥':'fogo','🌊':'mar|onda','🏞️':'rio','⛰️':'montanha','🏙️':'cidade','🌍':'mundo|terra|país','🚗':'carro','🚌':'ônibus','🚆':'trem','✈️':'avião','🚲':'bicicleta','🚪':'porta','🪟':'janela','🪑':'cadeira','🛏️':'cama','📱':'telefone|celular','💻':'computador','⏰':'relógio|hora','📅':'dia|data|semana','💰':'dinheiro','👕':'camisa|roupa','👟':'sapato','👁️':'olho','👂':'orelha|ouvido','👄':'boca','👃':'nariz','✋':'mão','🦶':'pé','❤️':'amor|coração','🎵':'música','🎉':'festa','⚽':'futebol|bola','0️⃣':'zero','1️⃣':'um|uma','2️⃣':'dois|duas','3️⃣':'três','4️⃣':'quatro','5️⃣':'cinco','6️⃣':'seis','7️⃣':'sete','8️⃣':'oito','9️⃣':'nove','🔟':'dez','🔴':'vermelho','🔵':'azul','🟢':'verde','🟡':'amarelo','⚫':'preto','⚪':'branco','✅':'sim','❌':'não','😀':'feliz|alegre','😢':'triste','🤤':'fome','🥤':'sede'}.items():
    for t in w.split('|'): E[t]=k
js='''/*MEDIA*/
const CULT=%s,EMO=%s;
const emo=p=>{for(const t of String(p||'').toLowerCase().split(/[\\/,;()]/)){const e=EMO[t.trim().replace(/^(o|a|os|as) /,'')];if(e)return e+' '}return ''};
function pic(t){const f=h('figure',{style:'margin:8px 0'});if(!t)return f;(async()=>{try{let d=null;const k='pic_'+t;try{d=JSON.parse(localStorage.getItem(k))}catch(e){}
if(!d){const j=await (await fetch('https://en.wikipedia.org/api/rest_v1/page/summary/'+encodeURIComponent(t))).json();if(!j.thumbnail)return f.remove();
const m=decodeURIComponent((j.originalimage||j.thumbnail).source).split('/'),n=m.includes('thumb')?m[m.length-2]:m[m.length-1];
d={s:j.thumbnail.source,u:'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(n),t:j.title};try{localStorage.setItem(k,JSON.stringify(d))}catch(e){}}
f.append(h('img',{src:d.s,alt:d.t,loading:'lazy',style:'max-width:100%%;max-height:220px;border-radius:10px',onerror:()=>f.remove()}),h('figcaption',{class:'mut'},d.t+' · ',h('a',{href:d.u,target:'_blank',rel:'noopener',style:'color:var(--b)'},'autor e licença')))}catch(e){f.remove()}})();return f}
const facet=(c,n)=>CULT[c]&&CULT[c][(n-1)%%12];
function facetCard(n){const x=course.level==='MI'&&facet(course.meta.code,n);return x?sec('🌍 '+x.h,'cultura',pic(x.i),h('p',{},x.t)):null}
function blockPic(b){if(b.img)return pic(b.img);const l=CULT[course.meta.code];if(!l)return null;const x=l.find(y=>y.h===b.h);return x?pic(x.i):b.type==='cultura'?pic(l[(b.h.length)%%12].i):null}
function dykPic(n){const l=CULT[course.meta.code];return l?pic(l[7+n%%5].i):null}
/*FIM MEDIA*/
'''%(json.dumps(C,ensure_ascii=False),json.dumps(E,ensure_ascii=False))
W='/home/claude/w/'; s=open(W+'index.html').read()
s=re.sub(r'/\*MEDIA\*/.*?/\*FIM MEDIA\*/\n','',s,flags=re.S)
def sub(a,b):
    global s
    if b in s: return
    assert s.count(a)==1,a; s=s.replace(a,b)
sub("function examples(a){return arr(a).map(x=>h('p',{},words(x.t,x.pt)", js+"function examples(a){return arr(a).map(x=>h('p',{},emo(x.pt),words(x.t,x.pt)") if '/*MEDIA*/' not in s else None
sub("sec(({regra:'🟢 ',pegadinha:'🟡 ',cultura:'🔵 ',falso:'🟣 '}[b.type]||'')+b.h,b.type,h('p',{},b.text)","sec(({regra:'🟢 ',pegadinha:'🟡 ',cultura:'🔵 ',falso:'🟣 '}[b.type]||'')+b.h,b.type,blockPic(b),h('p',{},b.text)")
sub("arr(th.dialogue).map(l=>h('p',{},h('b',{},l.who+': ')","arr(th.dialogue).map((l,i,a)=>h('p',{},[...new Set(a.map(z=>z.who))].indexOf(l.who)%2?'👨 ':'👩 ',h('b',{},l.who+': ')")
sub("theory.append(sec('Você sabia?','cultura',arr(th.didyouknow)","theory.append(sec('Você sabia?','cultura',dykPic(n),arr(th.didyouknow)")
sub("theory=h('div',{id:'theory'},sec(","theory=h('div',{id:'theory'},facetCard(n),sec(")
sub('"type":"regra|pegadinha|cultura|falso","h":"título"','"type":"regra|pegadinha|cultura|falso","img":"só em cultura: título exato de artigo da Wikipédia em inglês que ilustre o tema, do país do idioma","h":"título"')
s=re.sub(r"const EIXOS=\[.*?\];\n","",s); s=s.replace(", e um bloco \"Tema cultural\" sobre: '+EIXOS[n-1]+'. Só fatos seguros. '",", e um bloco de cultura sobre: '+((facet(course&&course.meta.code,n)||{}).h||'o país do idioma')+'. Só fatos seguros. '")
assert 'EIXOS' not in s
open(W+'index.html','w').write(s)
a='/home/claude/apk/apk.js'; t=open(a).read()
old="course.level==='MI'?h('p',{},h('b',{},'Tema cultural da aula: '),EIXOS[n-1]):null,"
if old in t: open(a,'w').write(t.replace(old,"facetCard(n),"))
json.dump(C,open('cultura.json','w'),ensure_ascii=False)
