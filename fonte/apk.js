/* ---------- APK: cursos e aulas sem IA, a partir das matrizes ---------- */
/* avisa que abriu bem; sem isso, a versão baixada é descartada */
setTimeout(()=>{const m=document.getElementById('main');if(window.AndroidApp&&m&&!m.textContent.startsWith('Carregando'))AndroidApp.ok()},1500);
const APKLANGS=[['en','Inglês','English','en-US','🇺🇸'],['es','Espanhol','Español','es-ES','🇪🇸'],['fr','Francês','Français','fr-FR','🇫🇷'],['it','Italiano','Italiano','it-IT','🇮🇹'],['de','Alemão','Deutsch','de-DE','🇩🇪'],['tr','Turco','Türkçe','tr-TR','🇹🇷'],['pl','Polonês','Polski','pl-PL','🇵🇱'],['ru','Russo','Русский','ru-RU','🇷🇺'],['uk','Ucraniano','Українська','uk-UA','🇺🇦'],['el','Grego','Ελληνικά','el-GR','🇬🇷'],['ar','Árabe','العربية','ar-SA','🇸🇦'],['he','Hebraico','עברית','he-IL','🇮🇱'],['hi','Hindi','हिन्दी','hi-IN','🇮🇳'],['ja','Japonês','日本語','ja-JP','🇯🇵'],['ko','Coreano','한국어','ko-KR','🇰🇷'],['zh','Mandarim','中文','zh-CN','🇨🇳'],['af','Africâner','Afrikaans','af-ZA','🇿🇦'],['ht','Crioulo haitiano','Kreyòl ayisyen','ht-HT','🇭🇹']];
function apkNovo(){const lang=h('select',{id:'lang'},APKLANGS.map(l=>h('option',{value:l[0]},l[1]))),level=h('select',{id:'level'},LEVELS.map(l=>h('option',{value:l},LNAME[l]))),
 mode=h('select',{id:'mode'},['Adulto','Teen','Kids'].map(m=>h('option',{value:m},m))),msg=h('p',{class:'no',role:'alert'});
 return h('div',{},h('h2',{},'Novo curso'),h('div',{class:'card'},h('label',{for:'lang'},'Idioma'),lang,h('label',{for:'level'},'Nível didático'),level,h('label',{for:'mode'},'Modo de idade'),mode,
  h('p',{class:'mut'},'Sem internet, o curso traz a matriz de cada aula (tema, objetivo e gramática; em inglês, também vocabulário com exercícios). Teoria completa e exercícios criados por IA só no app online.'),msg,
  h('button',{onclick:async()=>{const L=APKLANGS.find(l=>l[0]===lang.value),lv=level.value,id=slug(L[1])+'_'+lv+'_'+mode.value;
   let c=await load('co_'+id);
   if(!c){const meta={valid:true,namePt:L[1],nativeName:L[2],code:L[3],flag:L[4],rtl:L[0]==='ar'||L[0]==='he',nonLatin:['ru','uk','el','ar','he','hi','ja','ko','zh'].includes(L[0]),tutor:'da Série',greeting:'',greetingPt:'',intro:'Curso offline montado a partir da matriz didática.'};
    c={id,lang:L[1],level:lv,mode:mode.value,meta,custom:false};course=c;c.lessons=await themesFor();
    if(!c.lessons){course=null;return msg.textContent='Não há matriz para esta combinação.'}
    await save('co_'+id,c)}
   await openCourse(c);if(!prof.courses.some(x=>x.id===id))prof.courses.push({id,label:c.meta.flag+' '+c.lang+' · '+LNAME[c.level]+' · '+c.mode});
   prof.cur=id;view='hoje';await save('profile',prof);render()}},'Criar curso')))}
function apkList(title,list){return list&&list.length?sec(title,'',h('div',{},list.map(w=>{const [a,b]=String(w).split(' = ');return h('p',{},words(a,b),b?h('span',{class:'dash'},' — '+b):null,' ',course.lang==='Inglês'?spk(a):null)}))):null}
async function apkPlan(n){const p=await plan(n);return h('div',{},
 course.level==='MI'?h('p',{},h('b',{},'Tema cultural da aula: '),EIXOS[n-1]):null,p.theme?h('p',{},h('b',{},'Unidade: '),p.theme):null,p.cando?h('p',{},h('b',{},'Objetivo: '),p.cando):null,p.gram?h('p',{},h('b',{},'Gramática: '),p.gram):null,
 apkList('Vocabulário e verbos',p.words),apkList('Expressões, verbos compostos e usos',p.extra),
 p.concepts&&p.concepts.length?sec('Conceitos de referência (em inglês, com o sentido)','',h('p',{},p.concepts.join(' · '))):null)}
function apkExercises(pairs,total){const pick=shuffle(pairs).slice(0,total);return pick.map((p,i)=>{const others=shuffle(pairs.filter(x=>x[1]!==p[1])).slice(0,3),opts=shuffle([p,...others]),hear=i%2===1;
 return{skill:hear?'audicao':'leitura',d:1,type:'mc',q:hear?'Ouça e escolha o significado.':'O que significa “'+p[0]+'”?',say:hear?p[0]:undefined,options:opts.map(x=>x[1]),answer:opts.indexOf(p),explain:p[0]+' = '+p[1]}})}
const apkPairs=list=>(list||[]).map(w=>String(w).split(' = ')).filter(x=>x.length===2&&x[1]);
function apkMark(it){return prog.done[it.key]?h('p',{class:'ok'},'✓ Etapa já concluída.'):h('button',{onclick:async()=>{await complete(it,[],[]);view='hoje';curItem=null;render()}},'Marcar como estudada')}
function apkPractice(it,pairs,total){if(new Set(pairs.map(p=>p[1])).size<4)return apkMark(it);
 return h('div',{},h('h2',{},'Exercícios'),runner(apkExercises(pairs,total),(l,s)=>{if(!prog.done[it.key])complete(it,l,s)}))}
async function apkLesson(it){const p=await plan(it.n);return h('div',{},h('h2',{},'Aula '+num(it.n)+' · ',themeEl(it.n)),await apkPlan(it.n),apkPractice(it,apkPairs(p.words),8))}
async function apkReview(it){const from=it.kind==='rev'?it.n-5:0;let all=[];for(let n=from+1;n<=it.n;n++)all.push(...apkPairs((await plan(n)).words));
 const none=new Set(all.map(p=>p[1])).size<4;
 return h('div',{},h('h2',{},it.t),none&&it.kind==='prova'?h('p',{},'O provão deste curso precisa do app online.'):apkPractice(it,all,it.kind==='prova'?30:it.kind==='sim'?16:10))}
function apkMatriz(){const out=h('div'),sel=h('select',{'aria-label':'Aula'},course.lessons.map((l,i)=>h('option',{value:i+1},num(i+1)+' · '+l.t)));
 const show=async()=>out.replaceChildren(await apkPlan(+sel.value));sel.onchange=show;show();
 return h('div',{},h('h2',{},'Matriz didática'),h('p',{class:'mut'},'Consulte qualquer uma das 60 aulas deste curso.'),sel,out)}
