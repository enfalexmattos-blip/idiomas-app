import sys,re
p=sys.argv[1]; s=open(p).read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(a,c); s=s.replace(a,b)

# 1. estilo em cartões
css=r'''
<style>
:root{--navy:#10294d;--bg:#f2f3f8;--card:#fff;--tx:#1a1a1a;--mut:#687084;--line:#dfe2ea;--head:#a07d17;--t1:#e8f2ec;--t2:#f7efdc;--t3:#e8edf9}
@media (prefers-color-scheme:dark){:root{--bg:#0d1526;--card:#152038;--tx:#eef0f5;--mut:#a5adc0;--line:#2b3a5c;--head:#e8c35a;--t1:#17322b;--t2:#332c1a;--t3:#1b2947}}
header{background:var(--bg)!important;color:var(--tx)!important;padding:14px 16px 4px}
header b{font-size:1.45em!important;letter-spacing:0!important}header b i{font-style:normal;color:var(--head)}
header #sub{display:none}header small{color:var(--mut);font-weight:400!important;font-size:.75em}
#tabs{background:var(--bg)!important;padding:4px 16px!important}#tabs select{max-width:100%}
#tools{display:none!important}
nav{border-bottom:0!important;gap:6px!important;padding:8px 16px!important}
nav button.s{flex:1;background:transparent!important;border:0!important;border-radius:999px;color:var(--mut)!important}
nav button.s.on{background:var(--navy)!important;color:#fff!important}
main{padding-top:4px!important}
.card{border-radius:18px!important;padding:16px!important;border-color:var(--line)}
.regra,.pegadinha,.cultura,.falso{border-left-width:1px!important}
.hero .olho{color:var(--mut);font-size:.82em;text-transform:uppercase}.hero h2{color:var(--tx);margin:6px 0;font-size:1.45em;line-height:1.25}
.hero figure{margin:10px 0 0!important}.hero figure img{width:100%!important;max-height:280px!important;object-fit:cover;border-radius:14px!important}
.tom1,.tom2,.tom3{border:0!important}.tom1{background:var(--t1)}.tom2{background:var(--t2)}.tom3{background:var(--t3)}
.tom1 h3{color:var(--g)}.tom2 h3{color:var(--head)}.tom3 h3{color:var(--b)}
.chaves{display:flex;gap:6px}.chaves button{flex:1;border-radius:999px;padding:8px 4px;font-size:.92em}
.chaves button[aria-pressed=false]{background:var(--card);color:var(--tx);border-color:var(--line)}
.teclas{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin-top:8px}
.teclas button{background:var(--card);color:var(--tx);border-color:var(--line);min-width:38px;padding:8px;border-radius:10px}
.barra{background:var(--card);border-radius:12px;padding:8px 12px;margin-top:8px}.barra div{display:flex;justify-content:space-between}
.segs{display:flex;gap:4px;margin-top:4px}.segs i{flex:1;height:8px;border-radius:8px;background:var(--line)}.segs i.ok{background:var(--b)}
.menu button{display:block;width:100%;text-align:left;margin:8px 0;border-radius:14px;padding:13px 16px}
details.card summary{font-weight:700;cursor:pointer}
</style>
'''
i=s.index('</head>'); s=s[:i]+css+s[i:]

# 2. novas peças da aula, teclado, menu "Mais"
novo=r'''
/*LAYOUT53*/
const TUTOR={en:'Emily',es:'Carlos',fr:'Camille',it:'Giulia',de:'Lukas',tr:'Elif',pl:'Kasia',ru:'Anna',uk:'Olena',el:'Eleni',ar:'Layla',he:'Noa',ja:'Yuki',ko:'Minji',zh:'Li Wei'};
const TECLAS={en:'qwertyuiopasdfghjklzxcvbnm\'',es:'qwertyuiopasdfghjklñzxcvbnmáéíóúü¿¡',fr:'azertyuiopqsdfghjklmwxcvbnéèêëàâçîïôùûœ\'',it:'qwertyuiopasdfghjklzxcvbnmàèéìòù\'',de:'qwertzuiopüasdfghjklöäyxcvbnmß',tr:'ertyuıopğüasdfghjklşizcvbnmöç',pl:'qwertyuiopasdfghjklzxcvbnmąćęłńóśźż',ru:'йцукенгшщзхъфывапролджэячсмитьбюё',uk:'йцукенгшщзхїфівапролджєґячсмитьбю\'',el:';ςερτυθιοπασδφγηξκλζχψωβνμάέήίόύώ',ar:'ضصثقفغعهخحجدشسيبلاتنمكطئءؤرىةوزظذأإآ',he:'קראטוןםפשדגכעיחלךףזסבהנמצתץ',ja:'あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽゃゅょっー',ko:'ㅂㅈㄷㄱㅅㅛㅕㅑㅐㅔㅁㄴㅇㄹㅎㅗㅓㅏㅣㅋㅌㅊㅍㅠㅜㅡㅃㅉㄸㄲㅆㅒㅖ',zh:'qwertyuiopasdfghjklzxcvbnmāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ'};
/* junta as letras coreanas (jamo) em sílabas */
function hangul(t){const L='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ',V='ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ',T=' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ',VV={'ㅗㅏ':'ㅘ','ㅗㅐ':'ㅙ','ㅗㅣ':'ㅚ','ㅜㅓ':'ㅝ','ㅜㅔ':'ㅞ','ㅜㅣ':'ㅟ','ㅡㅣ':'ㅢ'},TT={'ㄱㅅ':'ㄳ','ㄴㅈ':'ㄵ','ㄴㅎ':'ㄶ','ㄹㄱ':'ㄺ','ㄹㅁ':'ㄻ','ㄹㅂ':'ㄼ','ㄹㅅ':'ㄽ','ㄹㅌ':'ㄾ','ㄹㅍ':'ㄿ','ㄹㅎ':'ㅀ','ㅂㅅ':'ㅄ'};
 let out='',l=null,v=null,f='';const fecha=()=>{if(l!==null&&v!==null)out+=String.fromCharCode(0xAC00+(L.indexOf(l)*21+V.indexOf(v))*28+Math.max(0,T.indexOf(f||' ')));else out+=(l||'')+(v||'');l=v=null;f=''};
 for(const c of t){if(V.includes(c)){if(f){const par=Object.keys(TT).find(k=>TT[k]===f);let prox;if(par){f=par[0];prox=par[1]}else{prox=f;f=''}fecha();l=prox;v=c}else if(v!==null&&VV[v+c])v=VV[v+c];else if(l!==null&&v===null)v=c;else{fecha();v=c}}
  else if(L.includes(c)){if(l!==null&&v!==null){if(!f&&T.includes(c))f=c;else if(f&&TT[f+c])f=TT[f+c];else{fecha();l=c}}else{fecha();l=c}}else{fecha();out+=c}}
 fecha();return out}
let tecladoAberto=false,tecladoTexto='',tecladoLingua='';
function teclado(){const c=lc();if(tecladoLingua!==c){tecladoLingua=c;tecladoTexto=''}const campo=h('input',{dir:course.meta.rtl?'rtl':'ltr',lang:course.meta.code,autocapitalize:'off',autocomplete:'off','aria-label':'Treino de digitação',placeholder:'Treine a digitação aqui'});
 let bruto=tecladoTexto;const mostrar=()=>{campo.value=c==='ko'?hangul(bruto):bruto;tecladoTexto=bruto};campo.oninput=()=>{bruto=campo.value;tecladoTexto=bruto};mostrar();
 const tecla=(t,fn)=>h('button',{lang:course.meta.code,onclick:fn},t);
 return h('div',{},h('p',{class:'mut'},'Campo de treino, não é exercício.'),campo,h('div',{class:'teclas',dir:course.meta.rtl?'rtl':'ltr'},Array.from(TECLAS[c]||TECLAS.en).map(k=>tecla(k,()=>{bruto+=k;mostrar()})),
  tecla('espaço',()=>{bruto+=' ';mostrar()}),tecla('⌫',()=>{bruto=Array.from(bruto).slice(0,-1).join('');mostrar()})))}
function chaves(){const box=h('div',{class:'card'}),draw=()=>{const b=(t,on,fn)=>h('button',{'aria-pressed':String(!!on),onclick:fn},t),pref=k=>async()=>{prof[k]=!prof[k];failed=false;toolbar();draw();soonFill();await save('profile',prof)};
  box.replaceChildren(h('h3',{},'Chaves de assistência'),h('div',{class:'chaves'},b('⌨ Teclado',tecladoAberto,()=>{tecladoAberto=!tecladoAberto;draw()}),b('Pronúncia',prof.pron,pref('pron')),b('Tradução',prof.tr,pref('tr'))),tecladoAberto?teclado():'')};draw();return box}
function identEx(e){return [e.q,e.say||'',e.options?e.options[e.answer]:e.answer].join('|')}
function progressoAula(n,ex){const box=h('div',{class:'card tom1',id:'progaula'}),draw=()=>{const feito=!!prog.done['L'+n],salvo=(prog.pos||{})['L'+n]||{};let total=0,ok=0;
  const barras=Object.entries(SKILLS).map(([k,v])=>{const l=ex.filter(e=>e.skill===k);if(!l.length)return null;const q=feito?l.length:l.filter(e=>salvo[identEx(e)]).length;total+=l.length;ok+=q;
   return h('div',{class:'barra'},h('div',{},h('span',{},v),h('span',{},q+'/'+l.length)),h('span',{class:'segs'},l.map((_,i)=>h('i',{class:i<q?'ok':''}))))});
  box.replaceChildren(h('h3',{},'Progresso oficial · '+ok+'/'+total),...barras.filter(Boolean))};draw();box.atualizar=draw;return box}
function cabecalho(n){const it='L'+n,feito=prog.done[it],x=course.level==='MI'&&facet(lc(),n),foto=x&&n<=12?pic(x.i):null;
 return h('div',{class:'card hero'},h('div',{class:'olho'},(course.level==='MI'?'Pré-A1':course.level)+' · Aula '+n+' de 60'),h('h2',{},themeEl(n)),h('div',{class:'mut'},'Tutor(a) '+(TUTOR[lc()]||course.meta.tutor)+' · '+(feito?'Aula concluída':'Aula em andamento')),foto)}
function curiosidade(n,th){const x=course.level==='MI'&&facet(lc(),n),d=arr(th.didyouknow);if(!x&&!d.length)return null;
 return h('div',{class:'card tom2'},h('h3',{},'💡 Curiosidade cultural'),x?[h('p',{},h('b',{},x.h)),h('p',{},x.t)]:h('p',{},d[0]))}
function mais(){const ir=(k,t)=>h('button',{class:'s',onclick:()=>{view=k;curItem=null;render()}},t),ok=k=>!(OFF&&(APK?['tutor','off']:['tutor','off','novo']).includes(k));
 return h('div',{class:'menu'},[['alfa','🔤 Alfabetização'],['musicas','🎵 Músicas'],course.level!=='MI'?['saude','🩺 Saúde']:null,['tutor','💬 Pergunte ao tutor'],['off','📥 Offline'],['novo','➕ Novo idioma']].filter(x=>x&&ok(x[0])).map(x=>ir(...x)),
  h('button',{class:'s',onclick:async()=>{prof.big=!prof.big;await save('profile',prof);render()}},prof.big?'🔎 Letras normais':'🔎 Letras maiores'),
  h('button',{class:'s',onclick:()=>{if(confirm('Desmarcar '+course.lang+'? O progresso fica salvo.'))removeCourse(course.id)}},'✖ Desmarcar '+course.lang))}
function topo(){const b=document.querySelector('header b');if(!b)return;
 if(course&&view!=='novo')b.replaceChildren(course.meta.flag+' '+course.lang+' ',h('i',{},'· '+LNAME[course.level]));else b.textContent='Idiomas do Mundo'}
function menuNav(){const sub=['mais','alfa','musicas','saude','tutor','off','novo','matriz'],aqui=sub.includes(view)?'mais':view==='progresso'?'progresso':'hoje';
 if(!course||view==='novo'&&!prof.courses.length)return $('nav').replaceChildren();
 $('nav').replaceChildren(...[['hoje','Aulas'],['progresso','Progresso'],['mais','Mais']].map(([k,t])=>h('button',{class:'s'+(aqui===k?' on':''),onclick:()=>{view=k;curItem=null;render()}},t)))}
/*FIM LAYOUT53*/
'''
rep("async function render(){verTag();",novo+"\nasync function render(){verTag();")

# navegação: três abas
a=s.index(" $('nav').replaceChildren(...[['alfa'"); b=s.index(" tabs();toolbar();",a)
s=s[:a]+" menuNav();topo();\n"+s[b:]
rep("musicas,saude,novo:APK?apkNovo:novo,hoje,","musicas,saude,mais,novo:APK?apkNovo:novo,hoje,") if "novo:APK?apkNovo:novo,hoje," in s else rep("musicas,saude,novo,hoje,","musicas,saude,mais,novo,hoje,")

# troca de idioma: uma caixa só, apenas quando há mais de um curso
a=s.index("function tabs(){"); b=s.index("/* ---------- tela de abertura",a)
s=s[:a]+'''function tabs(){$('tabs').replaceChildren(...(course&&view!=='novo'&&prof.courses.length>1?[h('select',{'aria-label':'Trocar idioma',onchange:e=>switchCourse(e.target.value)},prof.courses.map(c=>{const o=h('option',{value:c.id},c.label);o.selected=c.id===course.id;return o}))]:[]))}
'''+s[b:]

# abre sempre na aula
s=s.replace("==='MI'?'alfa':'hoje'","==='MI'?'hoje':'hoje'")

# 3. aula em cartões
a=s.index("function lessonView(n,th,ex){"); b=s.index("async function exportLesson(",a)
lv=s[a:b]
def r2(x,y):
    global lv; assert lv.count(x)==1,x; lv=lv.replace(x,y)
r2("r=h('div',{},h('h2',{},'Aula '+num(n)+' · ',themeEl(n)),th.cando?h('p',{},h('b',{},'Objetivo: '),th.cando):null,th.gram?h('p',{},h('b',{},'Gramática: '),th.gram):null,h('p',{class:'mut'},'Toque em uma palavra para abrir o dicionário.'));",
   "barras=progressoAula(n,ex),r=h('div',{},cabecalho(n),h('div',{class:'card tom1'},h('h3',{},'Objetivo da aula'),th.cando?h('p',{},th.cando):null,h('ul',{},arr(th.objectives).map(o=>h('li',{},o))),th.gram?h('p',{},h('b',{},'Gramática: '),th.gram):null),curiosidade(n,th),h('div',{class:'card tom3'},h('h3',{},'Passo 1 · Retomada do conteúdo'),aquecimento(n)),chaves(),barras,h('p',{class:'mut'},'Toque em uma palavra para abrir o dicionário.'));")
r2("h('div',{id:'theory'},facetCard(n),sec('Objetivos','',h('ul',{},arr(th.objectives).map(o=>h('li',{},o)))),arr(","h('div',{id:'theory'},arr(")
r2("theory.append(sec('Você sabia?','cultura',arr(th.didyouknow).map(t=>h('p',{},t))));",
   "const resto=arr(th.didyouknow).slice(course.level==='MI'&&facet(lc(),n)?0:1);if(resto.length)theory.append(sec('Você sabia?','cultura',resto.map(t=>h('p',{},t))));")
r2("r.append(passo(0,n),aquecimento(n),passo(1,n),","r.append(passo(1,n),")
r2("r.querySelector('h2').after(","barras.after(")
r2("(l,s)=>{if(!prog.done['L'+n])complete(it,l,s)},'L'+n)","(l,s)=>{if(!prog.done['L'+n])complete(it,l,s).then(barras.atualizar)},'L'+n)")
s=s[:a]+lv+s[b:]

# barras atualizam a cada acerto
rep("s.ok=true;el.querySelectorAll('button:not(.spk),input').forEach(x=>x.disabled=true);out.replaceChildren(h('p',{class:'ok'},'✓ '+(msg||'Correto!')));guardar(e,s);",
    "s.ok=true;el.querySelectorAll('button:not(.spk),input').forEach(x=>x.disabled=true);out.replaceChildren(h('p',{class:'ok'},'✓ '+(msg||'Correto!')));guardar(e,s);const pa=$('progaula');if(pa)pa.atualizar();")

# 4. aula primeiro; estratégia e contexto depois; chaves nas revisões
rep("el=h('div',{},cartaoEstrategia(item.n,!!el.querySelector('#passo1')),cartaoContexto(item.n),el);",
    "{const cx=cartaoContexto(item.n);if(cx)cx.removeAttribute('open');el=h('div',{},el,cx,cartaoEstrategia(item.n,!!el.querySelector('#passo1')))}\n  else if(item)el=h('div',{},chaves(),el);")
s=re.sub(r"const APPVER='[^']*'","const APPVER='5.3'",s)
open(p,'w').write(s)
