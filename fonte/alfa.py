import json,re
exec(open('alfa_data.py').read()); assert len(A)==18, len(A)
for c,l in A.items():
    for i in l: assert len(i)==6,(c,i)
ko_c={'g:ㄱ':0,'n:ㄴ':2,'d:ㄷ':3,'r:ㄹ':5,'m:ㅁ':6,'b:ㅂ':7,'s:ㅅ':9,'j:ㅈ':12,'h:ㅎ':18}
ko_v={'a':0,'eo':4,'o':8,'u':13,'eu':18,'i':20}
SY={c:[[x+y for y,_ in [(v[0] if len(v)>1 else '',0) for v in [w]] ] for x in [] for w in []] for c in []}
for c,(cs,vs) in S.items():
    SY[c]=[[[k[0]+(v[0] if len(v)>1 else ''),k[-1]+v[-1]] for v in vs] for k in cs]
SY['ko']=[[[chr(0xAC00+(n*21+j)*28),k.split(':')[0]+r] for r,j in ko_v.items()] for k,n in ko_c.items()]
if 'ja' not in SY:
    w=[[i[0],i[1]] for i in A['ja']]; SY['ja']=[w[i:i+5] for i in range(0,45,5)]
js='''/*ALFA*/
const ALFA=%s,SIL=%s;
let alfa={g:0,m:'aula'};
function alfabetizar(){const c=course.meta.code,all=ALFA[c];if(!all)return h('p',{},'Este idioma não tem alfabetizador.');
 const G=5,n=Math.ceil(all.length/G),done=prog.alfa||(prog.alfa={}),g=Math.min(alfa.g,n-1),set=all.slice(g*G,g*G+G),dir=course.meta.rtl?'rtl':'ltr';
 const go=(m,i)=>{alfa={g:i==null?g:i,m};render()};
 const big=(t,s)=>h('div',{lang:c,dir,style:'font-size:'+(s||64)+'px;line-height:1.3;text-align:center'},t);
 const say=x=>c==='zh'||/[\\u3130-\\u318F]/.test(x[0])?x[3]:x[0].split(' ')[0];
 const r=h('div',{},h('h2',{},'🔤 Alfabetização com '+({en:'Emily',es:'Carlos',fr:'Camille',ht:'Jean',it:'Giulia',de:'Lukas',tr:'Elif',pl:'Kasia',ru:'Anna',uk:'Olena',el:'Eleni',ar:'Layla',he:'Noa',hi:'Priya',ja:'Yuki',ko:'Minji',zh:'Li Wei',af:'Anika'}[c]||'o tutor')),h('p',{class:'mut'},'Lição '+(g+1)+' de '+n+' · '+Object.keys(done).length+' concluídas'),
  h('div',{},Array.from({length:n},(_,i)=>h('button',{class:'s',style:i===g?'outline:2px solid var(--b)':'',onclick:()=>go('aula',i)},(done[i]?'✓ ':'')+all.slice(i*G,i*G+G).map(x=>x[0].split(' ')[0]).join(' ')))),
  h('div',{},[['aula','1. Conhecer'],['escrever','2. Escrever'],['silabas','3. Sílabas'],['teste','4. Teste']].map(([m,t])=>h('button',{class:alfa.m===m?'':'s',onclick:()=>go(m)},t))));
 if(alfa.m==='aula'){r.append(h('p',{},'Vamos com calma: toque em 🔊, ouça, repita em voz alta três vezes e depois leia a palavra.'));
  set.forEach(x=>r.append(h('div',{class:'card'},big(x[0]),h('p',{},h('b',{},'Nome: '),x[1],' · ',h('b',{},'Som: '),x[2],' ',spk(say(x))),h('p',{},emo(x[5]),h('span',{lang:c,dir,style:'font-size:28px'},x[3]),' ',spk(x[3]),' ',h('i',{},x[4]),' = '+x[5]))))}
 if(alfa.m==='escrever'){r.append(h('p',{},'Passe o dedo por cima da letra clara. Depois toque em Limpar e escreva sozinho.'));
  set.forEach(x=>{const k=h('canvas',{width:300,height:220,style:'border:1px solid var(--b);border-radius:10px;touch-action:none;max-width:100%%;background:#fff'});const d=k.getContext('2d');let on=false,guide=true;
   const clear=()=>{d.clearRect(0,0,300,220);const t=x[0];d.fillStyle='#ddd';d.textAlign='center';d.textBaseline='middle';d.font=(t.length>5?48:120)+'px sans-serif';if(guide)d.fillText(t,150,115);d.strokeStyle='#1a4fa0';d.lineWidth=7;d.lineCap='round'};
   const at=e=>{const b=k.getBoundingClientRect();return[(e.clientX-b.left)*300/b.width,(e.clientY-b.top)*220/b.height]};
   k.onpointerdown=e=>{on=true;d.beginPath();d.moveTo(...at(e));try{k.setPointerCapture(e.pointerId)}catch(z){}};k.onpointermove=e=>{if(on){d.lineTo(...at(e));d.stroke()}};k.onpointerup=k.onpointercancel=()=>on=false;clear();
   r.append(h('div',{class:'card'},h('p',{},x[1]+' ',spk(say(x))),k,h('div',{},h('button',{class:'s',onclick:()=>{guide=true;clear()}},'Limpar'),h('button',{class:'s',onclick:()=>{guide=false;clear()}},'Sem modelo'))))})}
 if(alfa.m==='silabas'){const s=SIL[c];if(!s)r.append(h('p',{},'Neste idioma a leitura é treinada direto pelas palavras. Releia em voz alta:'),...set.map(x=>h('p',{},h('span',{lang:c,style:'font-size:28px'},x[3]),' ',spk(x[3]),' '+x[4])));
  else{r.append(h('p',{},'Junte os sons. Toque na sílaba para ouvir; a leitura em letras nossas é aproximada.'));
   s.forEach(row=>r.append(h('div',{dir,class:'card'},row.map(([t,l])=>h('button',{class:'s',lang:c,style:'font-size:28px;min-width:64px',onclick:()=>speak(t)},t,h('div',{class:'mut',style:'font-size:13px',dir:'ltr'},l))))))}}
 if(alfa.m==='teste'){let q=0,ok=0;const box=h('div',{class:'card'}),mix=a=>a.map(v=>[Math.random(),v]).sort((a,b)=>a[0]-b[0]).map(v=>v[1]);
  const qs=mix(set.flatMap(x=>[[x,0],[x,1]]));
  const next=()=>{if(q>=qs.length){const pass=ok>=qs.length*.8;if(pass){done[g]=1;save('pg_'+course.id,prog)}box.replaceChildren(h('p',{},'Acertou '+ok+' de '+qs.length+'. '+(pass?'Muito bem! Lição concluída.':'Vamos rever esta lição e tentar de novo.')),h('button',{onclick:()=>pass&&g+1<n?go('aula',g+1):go('aula')},pass&&g+1<n?'Próxima lição':'Rever'));return}
   const [x,t]=qs[q],others=mix(all.filter(y=>y!==x&&y[2]!==x[2])).slice(0,3),opts=mix([x,...others]),fb=h('p',{'aria-live':'polite'});let answered=false;
   box.replaceChildren(h('p',{class:'mut'},'Pergunta '+(q+1)+' de '+qs.length),t?h('p',{},'Qual é a letra com o som “'+x[2]+'” ('+x[1]+')?'):h('div',{},big(x[0]),h('p',{},'Qual é o nome e o som?')),
    ...opts.map(o=>h('button',{class:'s',lang:t?c:'pt',style:t?'font-size:36px':'',onclick:e=>{if(answered)return;answered=true;const y=o===x;if(y)ok++;e.currentTarget.style.background=y?'#cfc':'#fcc';fb.textContent=y?'Certo!':'Era: '+x[0]+' · '+x[1]+' · '+x[2];speak(say(x));box.append(h('button',{onclick:()=>{q++;next()}},'Continuar'))}},t?o[0]:o[1]+' · '+o[2])),fb)};
  next();r.append(box)}
 return r}
/*FIM ALFA*/
'''%(json.dumps(A,ensure_ascii=False),json.dumps(SY,ensure_ascii=False))
W='/home/claude/w/'; s=open(W+'index.html').read()
s=re.sub(r'/\*ALFA\*/.*?/\*FIM ALFA\*/\n','',s,flags=re.S)
s=s.replace('/*FIM MEDIA*/\n','/*FIM MEDIA*/\n'+js,1)
def sub(a,b):
    global s
    if b in s: return
    assert s.count(a)==1,a; s=s.replace(a,b)
sub("[['hoje','Hoje'],","[['alfa','🔤 Alfabetizar'],['hoje','Hoje'],")
sub("{novo,hoje,trilha,","{alfa:alfabetizar,novo,hoje,trilha,")
# curso MI abre direto no alfabetizador
sub("await openCourse(c);prof.cur=id;view='hoje';","await openCourse(c);prof.cur=id;view=c.level==='MI'?'alfa':'hoje';alfa={g:0,m:'aula'};")
open(W+'index.html','w').write(s)
for f in ('/home/claude/apk/build_html.py',):
    t=open(f).read(); t2=t.replace('"{novo,hoje,trilha,progresso,tema,tutor,matriz,off:offline}","{novo:APK?apkNovo:novo,','"{alfa:alfabetizar,novo,hoje,trilha,progresso,tema,tutor,matriz,off:offline}","{alfa:alfabetizar,novo:APK?apkNovo:novo,'); open(f,'w').write(t2)
json.dump(A,open('alfa.json','w'),ensure_ascii=False)
print({c:len(v) for c,v in A.items()})
