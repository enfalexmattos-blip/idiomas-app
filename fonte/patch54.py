# 5.4: imagens pelo contexto da aula + mapa "O idioma no mundo". Aplicar depois do patch53.py.
import sys,re,json,os
D=os.path.dirname(os.path.abspath(__file__))
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s; c=s.count(a); assert c==1,(a,c); s=s.replace(a,b)
C=json.load(open(D+'/urls54.json'))
MUNDO=open(D+'/mundo.json').read().replace('<','\\u003c')
sem=['Calendar','Life','Drinking','Hunger','Outer space','Tail','Gastronomy','Television set','History','Countryside','Skirt','Banquet','Noon','Clothing','Olfaction','Human nose','Brush','Door handle',
 'Jagiellonian University','Li Bai','Jazz','Hiragana','Spanish guitar','Sorbonne','Cedilla','Italian alphabet','Berlin Philharmonic','Turkish alphabet','Greek alphabet','Greek Orthodox Church','Dead Sea Scrolls','Hebrew alphabet']
troca={'Khata':'House','Oia, Greece':'House','Chicken as food':'Roast chicken','Tortilla':'Bread','Cookware and bakeware':'Saucepan','Star':'Pleiades','Doll':'Rag doll','Theatre':'Theater (structure)','Oven':'Kitchen stove'}
novo='''
/*IMG54*/
const SEMFOTO=new Set(%s);
Object.assign(TROCA,%s);Object.assign(URLS,%s);
/* fotos das palavras concretas ensinadas nesta aula */
function fotosAula(th){const L=arr(th.blocks).flatMap(b=>arr(b.examples)).concat(arr(th.vocab)),vis=new Set(),out=[];
 for(const e of L){if(out.length===2)break;if(!e||!e.pt)continue;const a=artigoDe(e);if(!a||vis.has(a)||PAG.t.has(a))continue;vis.add(a);const f=pic(a,String(e.t||'')+' = '+e.pt+' · ');if(f)out.push(f)}
 return out.length?h('div',{class:'fotosaula'},h('div',{class:'mut'},'Palavras desta aula'),h('div',{class:'g'},out)):null}
/*FIM IMG54*/
/*MUNDO54*/
const MUNDO=%s;
const CORM={o:'#1f6fd6',r:'#8b5cf6',u:'#f2a900'},NOMEM={o:'Oficial no país (na lei ou na prática)',r:'Oficial em parte do país',u:'Usado por 5%% ou mais da população, como segunda língua ou de minoria'};
function mapaMundo(d){const NS='http://www.w3.org/2000/svg',svg=document.createElementNS(NS,'svg'),cor={},pct={};svg.setAttribute('viewBox','0 0 1000 395');svg.setAttribute('role','img');svg.setAttribute('aria-label','Mapa-múndi com os países onde o idioma é usado');svg.setAttribute('class','mapam');
 for(const k of ['o','r','u'])for(const e of d[k])if(e[2])cor[e[2]]=CORM[k];
 const el=(t,a)=>{const x=document.createElementNS(NS,t);for(const k in a)x.setAttribute(k,a[k]);svg.append(x);return x};
 for(const id in MUNDO.paths)el('path',{d:MUNDO.paths[id],fill:cor[id]||'var(--line)',stroke:'var(--card)','stroke-width':'0.5'});
 for(const id in MUNDO.pts)if(cor[id])el('circle',{cx:MUNDO.pts[id][0],cy:MUNDO.pts[id][1],r:4,fill:cor[id]});
 return svg}
function mundoCard(aberto){const d=MUNDO.langs[lc()];if(!d)return null;
 const lista=k=>d[k].length?h('div',{},h('p',{},h('span',{class:'ponto',style:'background:'+CORM[k]}),h('b',{},NOMEM[k]+' ('+d[k].length+')')),h('p',{class:'paises'},d[k].map(e=>e[1]+(k==='u'&&e[3]?' ('+e[3]+'%%)':'')).join(' · '))):null;
 const box=h('details',{class:'card mundo'},h('summary',{},'🌍 '+course.lang+' no mundo'),
  h('p',{},h('b',{},'Falantes no total: '+d.t)),d.n?h('p',{},'Falantes nativos: '+d.n):null,h('p',{class:'mut'},'Fonte: '+d.f+'. Não existe contagem oficial única: os números são estimativas e mudam conforme o critério.'),
  mapaMundo(d),lista('o'),lista('r'),lista('u'),h('p',{class:'mut'},'Países e percentuais: Unicode CLDR 49. Mapa: Natural Earth.'));
 if(aberto)box.setAttribute('open','');return box}
function verMundo(){return h('div',{},mundoCard(true))}
/*FIM MUNDO54*/
''' % (json.dumps(sem,ensure_ascii=False),json.dumps(troca),json.dumps(C),MUNDO)
rep("const facet=(c,n)=>",novo+"const facet=(c,n)=>")
rep("function pic(t,legenda){if(t in TROCA)t=TROCA[t];if(!t||","function pic(t,legenda){if(t in TROCA)t=TROCA[t];if(!t||SEMFOTO.has(t)||")
rep("if(a in TROCA)a=TROCA[a];return a||''};","if(a in TROCA)a=TROCA[a];return SEMFOTO.has(a)?'':a||''};")
# abertura da aula: palavras ensinadas; foto cultural vai para a curiosidade
rep("function cabecalho(n){const it='L'+n,feito=prog.done[it],x=course.level==='MI'&&facet(lc(),n),foto=x&&n<=12?pic(x.i):null;","function cabecalho(n,th){const it='L'+n,feito=prog.done[it],foto=fotosAula(th);")
rep("h('div',{},cabecalho(n),","h('div',{},cabecalho(n,th),")
a=s.index("function curiosidade(n,th){"); b=s.index("function mais(){",a)
s=s[:a]+'''function curiosidade(n,th){const x=course.level==='MI'&&facet(lc(),n),d=arr(th.didyouknow);
 return h('div',{},x||d.length?h('div',{class:'card tom2'},h('h3',{},'💡 Curiosidade cultural'),x?[h('p',{},h('b',{},x.h)),h('p',{},x.t),n<=12?pic(x.i):null]:h('p',{},d[0])):null,mundoCard(n===1))}
'''+s[b:]
rep("['tutor','💬 Pergunte ao tutor'],","['mundo','🌍 O idioma no mundo'],['tutor','💬 Pergunte ao tutor'],")
rep("const sub=['mais','alfa',","const sub=['mais','mundo','alfa',")
rep("saude,mais,","saude,mais,mundo:verMundo,")
css='''<style>figure img{background:#fff}.fotosaula{margin-top:10px}.fotosaula .g{display:flex;gap:8px;align-items:flex-start}.fotosaula figure{flex:1;min-width:0;margin:4px 0!important}.hero .fotosaula figure img{height:150px;max-height:150px!important}
.mapam{width:100%;height:auto;margin:8px 0}.ponto{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px}.paises{font-size:.92em;line-height:1.5}</style>'''
i=s.index('</head>'); s=s[:i]+css+s[i:]
s=re.sub(r"const APPVER='[^']*'","const APPVER='5.4'",s)
open(p,'w').write(s)
