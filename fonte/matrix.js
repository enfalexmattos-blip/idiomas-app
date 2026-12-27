// Matriz didática: uma linha por aula. Usado pelo app e pela geração da planilha-base.
(function(root){
const LANGS={en:'Inglês',es:'Espanhol',fr:'Francês',it:'Italiano',de:'Alemão',tr:'Turco',pl:'Polonês',ru:'Russo',uk:'Ucraniano',el:'Grego',ar:'Árabe',he:'Hebraico',hi:'Hindi',ja:'Japonês',ko:'Coreano',zh:'Mandarim',af:'Africâner',ht:'Crioulo haitiano'};
const LV=['MI','A1','A2','B1','B2','C1','C2'],BASE={MI:0,A1:0,A2:60,B1:120,B2:180,C1:240,C2:300};
const STEPS=['apresentação e formação','usos, contrastes e exceções','produção guiada','integração e revisão'];
const HEAD=['Idioma','Nível','Nº da aula','Tema da unidade','Conteúdo gramatical (MI: alfabetização)','Vocabulário','Verbos','Expressões de vocabulário','Verbos frasais','Verbos preposicionados','Gírias','Palavrões','Expressões nativas','Situação','Auditoria de nível','Observações da auditoria','Modo de idade','Atualizada em'];
const WIDTH=[14,8,11,30,46,60,36,30,26,26,24,18,28,20,34,50,12,13];
const join=a=>[...new Set((a||[]).map(x=>String(x).trim()).filter(Boolean))].join('; ');
function rows(gr,en,units,records){
 const out=[],rec=Object.assign({},records);
 // cada item planejado aparece uma vez só, na primeira aula em que surge
 const seen={},once=(k,a)=>{seen[k]=seen[k]||new Set();return(a||[]).filter(x=>{const t=x.toLowerCase();if(seen[k].has(t))return false;seen[k].add(t);return true})};
 const codes=[...new Set([...Object.keys(LANGS),...Object.values(rec).map(r=>r.code)])];
 for(const code of codes)for(const lv of LV)for(let n=1;n<=60;n++){
  const key=code+'|'+lv+'|'+n,r=rec[key],g=gr[code],x=code==='en'&&lv!=='MI'?en[lv]?.[n-1]:null;
  if(!g&&!r)continue;
  const gram=!g?'':lv==='MI'?g.mi[n-1]:g.g[lv][Math.floor((n-1)/4)]+' ('+((n-1)%4+1)+'/4: '+STEPS[(n-1)%4]+')';
  const u=lv==='MI'?null:units[lv]?.[g&&g.o?g.o[lv][Math.floor((n-1)/4)]-1:Math.floor((n-1)/4)];
  const m=(planned,made)=>join([...once(code+made,planned),...(r&&r.bulk&&!r.lesson?once(code+made,r[made]):(r&&r[made])||[])]);
  const lex=[m(x?.v,'vocab'),m(x?.vb,'verbs'),m(null,'expressions'),m(x?.ph,'phrasal'),m(x?.pr,'prepositional'),m(x?.gi,'slang'),m(x?.pa,'profanity'),m(x?.ex,'native')];
  const has=lex.some(Boolean);
  const made=r&&(!r.bulk||r.lesson);
  const audit=r?(r.flags===null?'Pendente':r.flags.length?r.flags.length+' item(ns) a revisar (IA)':made?'Compatível (IA)':'Compatível (autoavaliação da IA)'):!has?'Sem conteúdo lexical':lv==='MI'?'Não auditada':'Não auditada';
  const note=r&&r.flags&&r.flags.length?r.flags.join(' | '):!r&&has?'Vocabulário e verbos: nível das listas CEFR-J (A1–B2) e Octanove (C1–C2). Demais colunas: proposta de IA, sem auditoria.':'';
  out.push([LANGS[code]||r.lang,lv,lv==='MI'?'MI-'+n:BASE[lv]+n,u?u[0]+' — '+u[1]:'',(r&&r.gram)||gram,...lex,made?'Aula elaborada':r?'Planejada, léxico preenchido por IA':'Planejada',audit,note,r?r.mode:'',r?r.date:'']);
 }
 return out}
root.MATRIZ={LANGS,HEAD,WIDTH,rows};
})(typeof window==='undefined'?module.exports:window);
